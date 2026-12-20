label speedfight51_stats:
    default tanya_shp = 45
    default tanya_shp_now = tanya_shp
    default tanya_karty = 0
    default tanya_mana = 0
    default tanya_zrodelko = 1
    default tanya_tarcza = 0

    default tanya_skala = 0
    default tanya_steeeeal = 0
    default tanya_drill = 0
    default tanya_rece = 0
    default tanya_stopy = 0
    default tanya_kolano = 0
    default tanya_brzuch = 0
    default tanya_potylice = 0
    

label speedfight51:
    label wybor_speedfight51:
        play music "audio/music/tanya_fight2.mp3"
        scene bg bal16
        show tanya fight zorder 10 at wrog3
        show screen tanya_speedstats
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

        $ tanya_shp_now = tanya_shp
        $ tanya_mana = 0
        $ tanya_zrodelko = 1
        $ tanya_karty = 0
        $ tanya_tarcza = 0

        $ tanya_skala = 0
        $ tanya_steeeeal = 0
        $ tanya_drill = 0
        $ tanya_rece = 0
        $ tanya_stopy = 0
        $ tanya_kolano = 0
        $ tanya_brzuch = 0
        $ tanya_potylice = 0

        if przebranie == 1:
            show luszcz fight1 zorder 10 at sojusznik3
        else:
            if przebranie == 2:
                show luszcz fight2 zorder 10 at sojusznik3
            else:
                show luszcz fight3 zorder 10 at sojusznik3

        burmistrz "Zaczynajmny!"

        label los_luszcz_speedfight51:
            if luszcz_karty == 4:
                jump los_tanya_speedfight51
            else:
                $ kostka = renpy.random.randint(1, 8)
                if kostka == 1 and luszcz_skala == 0:
                    $ luszcz_skala = 1
                    $ luszcz_karty += 1
                    jump los_luszcz_speedfight51
                else:
                    if kostka == 2 and luszcz_steeeeal == 0:
                        $ luszcz_steeeeal = 1
                        $ luszcz_karty += 1
                        jump los_luszcz_speedfight51
                    else:
                        if kostka == 3 and luszcz_drill == 0:
                            $ luszcz_drill = 1
                            $ luszcz_karty += 1
                            jump los_luszcz_speedfight51
                        else:
                            if kostka == 4 and luszcz_rece == 0:
                                $ luszcz_rece = 1
                                $ luszcz_karty += 1
                                jump los_luszcz_speedfight51
                            else:
                                if kostka == 5 and luszcz_stopy == 0:
                                    $ luszcz_stopy = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz_speedfight51
                                else:
                                    if kostka == 6 and luszcz_kolano == 0:
                                        $ luszcz_kolano = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz_speedfight51
                                    else:
                                        if kostka == 7 and luszcz_brzuch == 0:
                                            $ luszcz_brzuch = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz_speedfight51
                                        else:
                                            if kostka == 8 and luszcz_potylice == 0:
                                                $ luszcz_potylice = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz_speedfight51
                                            else:
                                                jump los_luszcz_speedfight51

        label los_tanya_speedfight51:
            if tanya_karty == 4:
                jump start_speedfight51
            else:
                $ kostka = renpy.random.randint(1, 8)
                if kostka == 1 and tanya_skala == 0:
                    $ tanya_skala = 1
                    $ tanya_karty += 1
                    jump los_tanya_speedfight51
                else:
                    if kostka == 2 and tanya_steeeeal == 0:
                        $ tanya_steeeeal = 1
                        $ tanya_karty += 1
                        jump los_tanya_speedfight51
                    else:
                        if kostka == 3 and tanya_drill == 0:
                            $ tanya_drill = 1
                            $ tanya_karty += 1
                            jump los_tanya_speedfight51
                        else:
                            if kostka == 4 and tanya_rece == 0:
                                $ tanya_rece = 1
                                $ tanya_karty += 1
                                jump los_tanya_speedfight51
                            else:
                                if kostka == 5 and tanya_stopy == 0:
                                    $ tanya_stopy = 1
                                    $ tanya_karty += 1
                                    jump los_tanya_speedfight51
                                else:
                                    if kostka == 6 and tanya_kolano == 0:
                                        $ tanya_kolano = 1
                                        $ tanya_karty += 1
                                        jump los_tanya_speedfight51
                                    else:
                                        if kostka == 7 and tanya_brzuch == 0:
                                            $ tanya_brzuch = 1
                                            $ tanya_karty += 1
                                            jump los_tanya_speedfight51
                                        else:
                                            if kostka == 8 and tanya_potylice == 0:
                                                $ tanya_potylice = 1
                                                $ tanya_karty += 1
                                                jump los_tanya_speedfight51
                                            else:
                                                jump los_tanya_speedfight51


        
    label start_speedfight51:
        show screen luszcz_karty_screen

        if luszcz_hp_now <= 0:
            hide screen tanya_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump przegranko_speedfight51
        
        if tanya_shp_now <= 0:
            hide screen tanya_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump wygranko_speedfight51
        
        if luszcz_mana + luszcz_zrodelko > 10:
            $ luszcz_mana = 10
        else:
            $ luszcz_mana += luszcz_zrodelko

        if tanya_mana + tanya_zrodelko > 10:
            $ tanya_mana = 10
        else:
            $ tanya_mana += tanya_zrodelko

        if luszcz_tarcza > 0:
            $ luszcz_tarcza -= 1

        label ruch1_speedfight51:
            menu:
                "{b}Twardy jak Skała (4){/b}" if luszcz_skala == 1:
                    if luszcz_mana < 4:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight51
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz1_speedfight51:
                            if luszcz_karty == 4:
                                $ luszcz_skala = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz1_speedfight51
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz1_speedfight51
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz1_speedfight51
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz1_speedfight51
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz1_speedfight51
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz1_speedfight51
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz1_speedfight51
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz1_speedfight51
                                                            else:
                                                                jump los_luszcz1_speedfight51
                        
                        $ luszcz_tarcza = 3
                        $ luszcz_mana -= 4
                        play sound "audio/sfx/shield.mp3"
                        show l_skala
                        hide screen luszcz_karty_screen
                        "{i}Łuszcz użył umięjetności ”Twardy jak Skała”{/i}"
                        hide l_skala
                        jump end_speedfight51

                "{b}Ręce, które leczą (8){/b}" if luszcz_rece == 1:
                    if luszcz_mana < 8:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight51
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz2_speedfight51:
                            if luszcz_karty == 4:
                                $ luszcz_rece = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz2_speedfight51
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz2_speedfight51
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz2_speedfight51
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz2_speedfight51
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz2_speedfight51
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz2_speedfight51
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz2_speedfight51
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz2_speedfight51
                                                            else:
                                                                jump los_luszcz2_speedfight51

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
                        jump end_speedfight51

                "{b}Steeeeal (3){/b}" if luszcz_steeeeal == 1:
                    if luszcz_mana < 3:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight51
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz3_speedfight51:
                            if luszcz_karty == 4:
                                $ luszcz_steeeeal = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz3_speedfight51
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz3_speedfight51
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz3_speedfight51
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz3_speedfight51
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz3_speedfight51
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz3_speedfight51
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz3_speedfight51
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz3_speedfight51
                                                            else:
                                                                jump los_luszcz3_speedfight51

                        if luszcz_mana + tanya_mana // 2 <= 10:
                            $ luszcz_mana = luszcz_mana + tanya_mana // 2
                        else:
                            $ luszcz_mana = 10
                        
                        $ tanya_mana = tanya_mana // 2
                        $ luszcz_mana -= 3
                        play sound "audio/sfx/steal.mp3"
                        show l_steeeeal
                        hide screen luszcz_karty_screen
                        "{i}Łuszcz użył umięjetności ”Steeeeal”{/i}"
                        hide l_steeeeal
                        jump end_speedfight51

                "{b}Drill, baby, drill (10){/b}" if luszcz_drill == 1:
                    if luszcz_mana < 10:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight51
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz4_speedfight51:
                            if luszcz_karty == 4:
                                $ luszcz_drill = 2
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz4_speedfight51
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz4_speedfight51
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz4_speedfight51
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz4_speedfight51
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz4_speedfight51
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz4_speedfight51
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz4_speedfight51
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz4_speedfight51
                                                            else:
                                                                jump los_luszcz4_speedfight51

                        $ luszcz_zrodelko += 1
                        $ luszcz_mana -= 10
                        play sound "audio/sfx/drill.mp3"
                        show l_drill
                        hide screen luszcz_karty_screen
                        "{i}Łuszcz użył umięjetności ”Drill, baby, drill”{/i}"
                        hide l_drill
                        jump end_speedfight51

                "{b}Atak wymierzony w stopy (1){/b}" if luszcz_stopy == 1:
                    if luszcz_mana < 1:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight51
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz5_speedfight51:
                            if luszcz_karty == 4:
                                $ luszcz_stopy = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz5_speedfight51
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz5_speedfight51
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz5_speedfight51
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz5_speedfight51
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz5_speedfight51
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz5_speedfight51
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz5_speedfight51
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz5_speedfight51
                                                            else:
                                                                jump los_luszcz5_speedfight51

                        if tanya_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_stopy
                            $ luszcz_mana -= 1
                            "{i}*Łuszcz próbował wykonać atak wymierzony w stopy*{/i}"
                            hide l_stopy
                            jump end_speedfight51

                        if tanya_kolano == 1 and tanya_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ luszcz_hp_now -= 4

                                $ tanya_karty -= 1
                                label los_tanya10_speedfight51:
                                    if tanya_karty == 4:
                                        $ tanya_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and tanya_skala == 0:
                                            $ tanya_skala = 1
                                            $ tanya_karty += 1
                                            jump los_tanya10_speedfight51
                                        else:
                                            if kostka == 2 and tanya_steeeeal == 0:
                                                $ tanya_steeeeal = 1
                                                $ tanya_karty += 1
                                                jump los_tanya10_speedfight51
                                            else:
                                                if kostka == 3 and tanya_drill == 0:
                                                    $ tanya_drill = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya10_speedfight51
                                                else:
                                                    if kostka == 4 and tanya_rece == 0:
                                                        $ tanya_rece = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya10_speedfight51
                                                    else:
                                                        if kostka == 5 and tanya_stopy == 0:
                                                            $ tanya_stopy = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya10_speedfight51
                                                        else:
                                                            if kostka == 6 and tanya_kolano == 0:
                                                                $ tanya_kolano = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya10_speedfight51
                                                            else:
                                                                if kostka == 7 and tanya_brzuch == 0:
                                                                    $ tanya_brzuch = 1
                                                                    $ tanya_karty += 1
                                                                    jump los_tanya10_speedfight51
                                                                else:
                                                                    if kostka == 8 and tanya_potylice == 0:
                                                                        $ tanya_potylice = 1
                                                                        $ tanya_karty += 1
                                                                        jump los_tanya10_speedfight51
                                                                    else:
                                                                        jump los_tanya10_speedfight51

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ tanya_mana -= 3
                                "{i}*Tanya kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_stopy
                                hide p_kolano
                                jump end_speedfight51

                        if tanya_stopy == 1 and tanya_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ tanya_karty -= 1
                                label los_tanya11_speedfight51:
                                    if tanya_karty == 4:
                                        $ tanya_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and tanya_skala == 0:
                                            $ tanya_skala = 1
                                            $ tanya_karty += 1
                                            jump los_tanya11_speedfight51
                                        else:
                                            if kostka == 2 and tanya_steeeeal == 0:
                                                $ tanya_steeeeal = 1
                                                $ tanya_karty += 1
                                                jump los_tanya11_speedfight51
                                            else:
                                                if kostka == 3 and tanya_drill == 0:
                                                    $ tanya_drill = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya11_speedfight51
                                                else:
                                                    if kostka == 4 and tanya_rece == 0:
                                                        $ tanya_rece = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya11_speedfight51
                                                    else:
                                                        if kostka == 5 and tanya_stopy == 0:
                                                            $ tanya_stopy = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya11_speedfight51
                                                        else:
                                                            if kostka == 6 and tanya_kolano == 0:
                                                                $ tanya_kolano = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya11_speedfight51
                                                            else:
                                                                if kostka == 7 and tanya_brzuch == 0:
                                                                    $ tanya_brzuch = 1
                                                                    $ tanya_karty += 1
                                                                    jump los_tanya11_speedfight51
                                                                else:
                                                                    if kostka == 8 and tanya_potylice == 0:
                                                                        $ tanya_potylice = 1
                                                                        $ tanya_karty += 1
                                                                        jump los_tanya11_speedfight51
                                                                    else:
                                                                        jump los_tanya11_speedfight51

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ tanya_mana -= 1
                                "{i}*Tanya kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_stopy
                                hide p_stopy
                                jump end_speedfight51
                        
                        if tanya_brzuch == 1 and tanya_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ tanya_shp_now -= 1
                                $ tanya_karty -= 1
                                label los_tanya12_speedfight51:
                                    if tanya_karty == 4:
                                        $ tanya_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and tanya_skala == 0:
                                            $ tanya_skala = 1
                                            $ tanya_karty += 1
                                            jump los_tanya12_speedfight51
                                        else:
                                            if kostka == 2 and tanya_steeeeal == 0:
                                                $ tanya_steeeeal = 1
                                                $ tanya_karty += 1
                                                jump los_tanya12_speedfight51
                                            else:
                                                if kostka == 3 and tanya_drill == 0:
                                                    $ tanya_drill = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya12_speedfight51
                                                else:
                                                    if kostka == 4 and tanya_rece == 0:
                                                        $ tanya_rece = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya12_speedfight51
                                                    else:
                                                        if kostka == 5 and tanya_stopy == 0:
                                                            $ tanya_stopy = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya12_speedfight51
                                                        else:
                                                            if kostka == 6 and tanya_kolano == 0:
                                                                $ tanya_kolano = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya12_speedfight51
                                                            else:
                                                                if kostka == 7 and tanya_brzuch == 0:
                                                                    $ tanya_brzuch = 1
                                                                    $ tanya_karty += 1
                                                                    jump los_tanya12_speedfight51
                                                                else:
                                                                    if kostka == 8 and tanya_potylice == 0:
                                                                        $ tanya_potylice = 1
                                                                        $ tanya_karty += 1
                                                                        jump los_tanya12_speedfight51
                                                                    else:
                                                                        jump los_tanya12_speedfight51

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ tanya_mana -= 5
                                "{i}*Tanya kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_stopy
                                hide p_brzuch
                                jump end_speedfight51
                        
                        if tanya_potylice == 1 and tanya_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ tanya_shp_now -= 11
                                $ tanya_karty -= 1
                                label los_tanya13_speedfight51:
                                    if tanya_karty == 4:
                                        $ tanya_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and tanya_skala == 0:
                                            $ tanya_skala = 1
                                            $ tanya_karty += 1
                                            jump los_tanya13_speedfight51
                                        else:
                                            if kostka == 2 and tanya_steeeeal == 0:
                                                $ tanya_steeeeal = 1
                                                $ tanya_karty += 1
                                                jump los_tanya13_speedfight51
                                            else:
                                                if kostka == 3 and tanya_drill == 0:
                                                    $ tanya_drill = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya13_speedfight51
                                                else:
                                                    if kostka == 4 and tanya_rece == 0:
                                                        $ tanya_rece = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya13_speedfight51
                                                    else:
                                                        if kostka == 5 and tanya_stopy == 0:
                                                            $ tanya_stopy = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya13_speedfight51
                                                        else:
                                                            if kostka == 6 and tanya_kolano == 0:
                                                                $ tanya_kolano = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya13_speedfight51
                                                            else:
                                                                if kostka == 7 and tanya_brzuch == 0:
                                                                    $ tanya_brzuch = 1
                                                                    $ tanya_karty += 1
                                                                    jump los_tanya13_speedfight51
                                                                else:
                                                                    if kostka == 8 and tanya_potylice == 0:
                                                                        $ tanya_potylice = 1
                                                                        $ tanya_karty += 1
                                                                        jump los_tanya13_speedfight51
                                                                    else:
                                                                        jump los_tanya13_speedfight51

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ tanya_mana -= 7
                                "{i}*Tanya kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_stopy
                                hide p_potylice
                                jump end_speedfight51
                        
                        play sound "audio/sfx/stopy.mp3"
                        hide screen luszcz_karty_screen
                        show l_stopy
                        $ luszcz_mana -= 1
                        $ tanya_shp_now -= 1
                        "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"
                        hide l_stopy
                        jump end_speedfight51

                "{b}Atak wymierzony w kolano (3){/b}" if luszcz_kolano == 1:
                    if luszcz_mana < 3:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight51
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz6_speedfight51:
                            if luszcz_karty == 4:
                                $ luszcz_kolano = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz6_speedfight51
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz6_speedfight51
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz6_speedfight51
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz6_speedfight51
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz6_speedfight51
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz6_speedfight51
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz6_speedfight51
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz6_speedfight51
                                                            else:
                                                                jump los_luszcz6_speedfight51

                        if tanya_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_kolano
                            $ luszcz_mana -= 3
                            "{i}*Łuszcz próbował wykonać atak wymierzony w kolano*{/i}"
                            hide l_kolano
                            jump end_speedfight51

                        if tanya_brzuch == 1 and tanya_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ luszcz_hp_now -= 7
                                $ tanya_karty -= 1
                                label los_tanya14_speedfight51:
                                    if tanya_karty == 4:
                                        $ tanya_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and tanya_skala == 0:
                                            $ tanya_skala = 1
                                            $ tanya_karty += 1
                                            jump los_tanya14_speedfight51
                                        else:
                                            if kostka == 2 and tanya_steeeeal == 0:
                                                $ tanya_steeeeal = 1
                                                $ tanya_karty += 1
                                                jump los_tanya14_speedfight51
                                            else:
                                                if kostka == 3 and tanya_drill == 0:
                                                    $ tanya_drill = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya14_speedfight51
                                                else:
                                                    if kostka == 4 and tanya_rece == 0:
                                                        $ tanya_rece = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya14_speedfight51
                                                    else:
                                                        if kostka == 5 and tanya_stopy == 0:
                                                            $ tanya_stopy = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya14_speedfight51
                                                        else:
                                                            if kostka == 6 and tanya_kolano == 0:
                                                                $ tanya_kolano = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya14_speedfight51
                                                            else:
                                                                if kostka == 7 and tanya_brzuch == 0:
                                                                    $ tanya_brzuch = 1
                                                                    $ tanya_karty += 1
                                                                    jump los_tanya14_speedfight51
                                                                else:
                                                                    if kostka == 8 and tanya_potylice == 0:
                                                                        $ tanya_potylice = 1
                                                                        $ tanya_karty += 1
                                                                        jump los_tanya14_speedfight51
                                                                    else:
                                                                        jump los_tanya14_speedfight51

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ tanya_mana -= 5
                                "{i}*Tanya kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_kolano
                                hide p_brzuch
                                jump end_speedfight51
                        
                        if tanya_kolano == 1 and tanya_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ tanya_karty -= 1
                                label los_tanya15_speedfight51:
                                    if tanya_karty == 4:
                                        $ tanya_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and tanya_skala == 0:
                                            $ tanya_skala = 1
                                            $ tanya_karty += 1
                                            jump los_tanya15_speedfight51
                                        else:
                                            if kostka == 2 and tanya_steeeeal == 0:
                                                $ tanya_steeeeal = 1
                                                $ tanya_karty += 1
                                                jump los_tanya15_speedfight51
                                            else:
                                                if kostka == 3 and tanya_drill == 0:
                                                    $ tanya_drill = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya15_speedfight51
                                                else:
                                                    if kostka == 4 and tanya_rece == 0:
                                                        $ tanya_rece = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya15_speedfight51
                                                    else:
                                                        if kostka == 5 and tanya_stopy == 0:
                                                            $ tanya_stopy = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya15_speedfight51
                                                        else:
                                                            if kostka == 6 and tanya_kolano == 0:
                                                                $ tanya_kolano = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya15_speedfight51
                                                            else:
                                                                if kostka == 7 and tanya_brzuch == 0:
                                                                    $ tanya_brzuch = 1
                                                                    $ tanya_karty += 1
                                                                    jump los_tanya15_speedfight51
                                                                else:
                                                                    if kostka == 8 and tanya_potylice == 0:
                                                                        $ tanya_potylice = 1
                                                                        $ tanya_karty += 1
                                                                        jump los_tanya15_speedfight51
                                                                    else:
                                                                        jump los_tanya15_speedfight51

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ tanya_mana -= 3
                                "{i}*Tanya kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_kolano
                                hide p_kolano
                                jump end_speedfight51
                        
                        if tanya_potylice == 1 and tanya_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ tanya_shp_now -= 4
                                $ tanya_karty -= 1
                                label los_tanya16_speedfight51:
                                    if tanya_karty == 4:
                                        $ tanya_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and tanya_skala == 0:
                                            $ tanya_skala = 1
                                            $ tanya_karty += 1
                                            jump los_tanya16_speedfight51
                                        else:
                                            if kostka == 2 and tanya_steeeeal == 0:
                                                $ tanya_steeeeal = 1
                                                $ tanya_karty += 1
                                                jump los_tanya16_speedfight51
                                            else:
                                                if kostka == 3 and tanya_drill == 0:
                                                    $ tanya_drill = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya16_speedfight51
                                                else:
                                                    if kostka == 4 and tanya_rece == 0:
                                                        $ tanya_rece = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya16_speedfight51
                                                    else:
                                                        if kostka == 5 and tanya_stopy == 0:
                                                            $ tanya_stopy = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya16_speedfight51
                                                        else:
                                                            if kostka == 6 and tanya_kolano == 0:
                                                                $ tanya_kolano = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya16_speedfight51
                                                            else:
                                                                if kostka == 7 and tanya_brzuch == 0:
                                                                    $ tanya_brzuch = 1
                                                                    $ tanya_karty += 1
                                                                    jump los_tanya16_speedfight51
                                                                else:
                                                                    if kostka == 8 and tanya_potylice == 0:
                                                                        $ tanya_potylice = 1
                                                                        $ tanya_karty += 1
                                                                        jump los_tanya16_speedfight51
                                                                    else:
                                                                        jump los_tanya16_speedfight51

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ tanya_mana -= 7
                                "{i}*Tanya kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_kolano
                                hide p_potylice
                                jump end_speedfight51
                        
                        if tanya_stopy == 1 and tanya_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ tanya_shp_now -= 5
                                $ tanya_karty -= 1
                                label los_tanya17_speedfight51:
                                    if tanya_karty == 4:
                                        $ tanya_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and tanya_skala == 0:
                                            $ tanya_skala = 1
                                            $ tanya_karty += 1
                                            jump los_tanya17_speedfight51
                                        else:
                                            if kostka == 2 and tanya_steeeeal == 0:
                                                $ tanya_steeeeal = 1
                                                $ tanya_karty += 1
                                                jump los_tanya17_speedfight51
                                            else:
                                                if kostka == 3 and tanya_drill == 0:
                                                    $ tanya_drill = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya17_speedfight51
                                                else:
                                                    if kostka == 4 and tanya_rece == 0:
                                                        $ tanya_rece = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya17_speedfight51
                                                    else:
                                                        if kostka == 5 and tanya_stopy == 0:
                                                            $ tanya_stopy = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya17_speedfight51
                                                        else:
                                                            if kostka == 6 and tanya_kolano == 0:
                                                                $ tanya_kolano = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya17_speedfight51
                                                            else:
                                                                if kostka == 7 and tanya_brzuch == 0:
                                                                    $ tanya_brzuch = 1
                                                                    $ tanya_karty += 1
                                                                    jump los_tanya17_speedfight51
                                                                else:
                                                                    if kostka == 8 and tanya_potylice == 0:
                                                                        $ tanya_potylice = 1
                                                                        $ tanya_karty += 1
                                                                        jump los_tanya17_speedfight51
                                                                    else:
                                                                        jump los_tanya17_speedfight51

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ tanya_mana -= 1
                                "{i}*Tanya kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_kolano
                                hide p_stopy
                                jump end_speedfight51
                        
                        play sound "audio/sfx/kolano.mp3"
                        hide screen luszcz_karty_screen
                        show l_kolano
                        $ luszcz_mana -= 3
                        $ tanya_shp_now -= 4
                        "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"
                        hide l_kolano
                        jump end_speedfight51

                "{b}Atak wymierzony w brzuch (5){/b}" if luszcz_brzuch == 1:
                    if luszcz_mana < 5:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight51
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz7_speedfight51:
                            if luszcz_karty == 4:
                                $ luszcz_brzuch = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz7_speedfight51
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz7_speedfight51
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz7_speedfight51
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz7_speedfight51
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz7_speedfight51
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz7_speedfight51
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz7_speedfight51
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz7_speedfight51
                                                            else:
                                                                jump los_luszcz7_speedfight51

                        if tanya_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_brzuch
                            $ luszcz_mana -= 5
                            "{i}*Łuszcz próbował wykonać atak wymierzony w brzuch*{/i}"
                            hide l_brzuch
                            jump end_speedfight51

                        if tanya_potylice == 1 and tanya_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ luszcz_hp_now -= 10
                                $ tanya_karty -= 1
                                label los_tanya18_speedfight51:
                                    if tanya_karty == 4:
                                        $ tanya_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and tanya_skala == 0:
                                            $ tanya_skala = 1
                                            $ tanya_karty += 1
                                            jump los_tanya18_speedfight51
                                        else:
                                            if kostka == 2 and tanya_steeeeal == 0:
                                                $ tanya_steeeeal = 1
                                                $ tanya_karty += 1
                                                jump los_tanya18_speedfight51
                                            else:
                                                if kostka == 3 and tanya_drill == 0:
                                                    $ tanya_drill = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya18_speedfight51
                                                else:
                                                    if kostka == 4 and tanya_rece == 0:
                                                        $ tanya_rece = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya18_speedfight51
                                                    else:
                                                        if kostka == 5 and tanya_stopy == 0:
                                                            $ tanya_stopy = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya18_speedfight51
                                                        else:
                                                            if kostka == 6 and tanya_kolano == 0:
                                                                $ tanya_kolano = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya18_speedfight51
                                                            else:
                                                                if kostka == 7 and tanya_brzuch == 0:
                                                                    $ tanya_brzuch = 1
                                                                    $ tanya_karty += 1
                                                                    jump los_tanya18_speedfight51
                                                                else:
                                                                    if kostka == 8 and tanya_potylice == 0:
                                                                        $ tanya_potylice = 1
                                                                        $ tanya_karty += 1
                                                                        jump los_tanya18_speedfight51
                                                                    else:
                                                                        jump los_tanya18_speedfight51

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ tanya_mana -= 7
                                "{i}*Tanya kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_brzuch
                                hide p_potylice
                                jump end_speedfight51

                        if tanya_brzuch == 1 and tanya_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ tanya_karty -= 1
                                label los_tanya19_speedfight51:
                                    if tanya_karty == 4:
                                        $ tanya_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and tanya_skala == 0:
                                            $ tanya_skala = 1
                                            $ tanya_karty += 1
                                            jump los_tanya19_speedfight51
                                        else:
                                            if kostka == 2 and tanya_steeeeal == 0:
                                                $ tanya_steeeeal = 1
                                                $ tanya_karty += 1
                                                jump los_tanya19_speedfight51
                                            else:
                                                if kostka == 3 and tanya_drill == 0:
                                                    $ tanya_drill = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya19_speedfight51
                                                else:
                                                    if kostka == 4 and tanya_rece == 0:
                                                        $ tanya_rece = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya19_speedfight51
                                                    else:
                                                        if kostka == 5 and tanya_stopy == 0:
                                                            $ tanya_stopy = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya19_speedfight51
                                                        else:
                                                            if kostka == 6 and tanya_kolano == 0:
                                                                $ tanya_kolano = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya19_speedfight51
                                                            else:
                                                                if kostka == 7 and tanya_brzuch == 0:
                                                                    $ tanya_brzuch = 1
                                                                    $ tanya_karty += 1
                                                                    jump los_tanya19_speedfight51
                                                                else:
                                                                    if kostka == 8 and tanya_potylice == 0:
                                                                        $ tanya_potylice = 1
                                                                        $ tanya_karty += 1
                                                                        jump los_tanya19_speedfight51
                                                                    else:
                                                                        jump los_tanya19_speedfight51

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ tanya_mana -= 5
                                "{i}*Tanya kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_brzuch
                                hide p_brzuch
                                jump end_speedfight51
                        
                        if tanya_stopy == 1 and tanya_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ tanya_shp_now -= 7
                                $ tanya_karty -= 1
                                label los_tanya20_speedfight51:
                                    if tanya_karty == 4:
                                        $ tanya_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and tanya_skala == 0:
                                            $ tanya_skala = 1
                                            $ tanya_karty += 1
                                            jump los_tanya20_speedfight51
                                        else:
                                            if kostka == 2 and tanya_steeeeal == 0:
                                                $ tanya_steeeeal = 1
                                                $ tanya_karty += 1
                                                jump los_tanya20_speedfight51
                                            else:
                                                if kostka == 3 and tanya_drill == 0:
                                                    $ tanya_drill = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya20_speedfight51
                                                else:
                                                    if kostka == 4 and tanya_rece == 0:
                                                        $ tanya_rece = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya20_speedfight51
                                                    else:
                                                        if kostka == 5 and tanya_stopy == 0:
                                                            $ tanya_stopy = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya20_speedfight51
                                                        else:
                                                            if kostka == 6 and tanya_kolano == 0:
                                                                $ tanya_kolano = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya20_speedfight51
                                                            else:
                                                                if kostka == 7 and tanya_brzuch == 0:
                                                                    $ tanya_brzuch = 1
                                                                    $ tanya_karty += 1
                                                                    jump los_tanya20_speedfight51
                                                                else:
                                                                    if kostka == 8 and tanya_potylice == 0:
                                                                        $ tanya_potylice = 1
                                                                        $ tanya_karty += 1
                                                                        jump los_tanya20_speedfight51
                                                                    else:
                                                                        jump los_tanya20_speedfight51

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ tanya_mana -= 1
                                "{i}*Tanya kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_brzuch
                                hide p_stopy
                                jump end_speedfight51
                        
                        if tanya_kolano == 1 and tanya_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ tanya_shp_now -= 11
                                $ tanya_karty -= 1
                                label los_tanya21_speedfight51:
                                    if tanya_karty == 4:
                                        $ tanya_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and tanya_skala == 0:
                                            $ tanya_skala = 1
                                            $ tanya_karty += 1
                                            jump los_tanya21_speedfight51
                                        else:
                                            if kostka == 2 and tanya_steeeeal == 0:
                                                $ tanya_steeeeal = 1
                                                $ tanya_karty += 1
                                                jump los_tanya21_speedfight51
                                            else:
                                                if kostka == 3 and tanya_drill == 0:
                                                    $ tanya_drill = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya21_speedfight51
                                                else:
                                                    if kostka == 4 and tanya_rece == 0:
                                                        $ tanya_rece = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya21_speedfight51
                                                    else:
                                                        if kostka == 5 and tanya_stopy == 0:
                                                            $ tanya_stopy = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya21_speedfight51
                                                        else:
                                                            if kostka == 6 and tanya_kolano == 0:
                                                                $ tanya_kolano = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya21_speedfight51
                                                            else:
                                                                if kostka == 7 and tanya_brzuch == 0:
                                                                    $ tanya_brzuch = 1
                                                                    $ tanya_karty += 1
                                                                    jump los_tanya21_speedfight51
                                                                else:
                                                                    if kostka == 8 and tanya_potylice == 0:
                                                                        $ tanya_potylice = 1
                                                                        $ tanya_karty += 1
                                                                        jump los_tanya21_speedfight51
                                                                    else:
                                                                        jump los_tanya21_speedfight51

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ tanya_mana -= 3
                                "{i}*Tanya kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_brzuch
                                hide p_kolano
                                jump end_speedfight51
                        
                        play sound "audio/sfx/brzuch.mp3"
                        hide screen luszcz_karty_screen
                        show l_brzuch
                        $ luszcz_mana -= 5
                        $ tanya_shp_now -= 7
                        "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"
                        hide l_brzuch
                        jump end_speedfight51

                "{b}Atak wymierzony w potylicę (7){/b}" if luszcz_potylice == 1:
                    if luszcz_mana < 7:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight51
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz8_speedfight51:
                            if luszcz_karty == 4:
                                $ luszcz_potylice = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz8_speedfight51
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz8_speedfight51
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz8_speedfight51
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz8_speedfight51
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz8_speedfight51
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz8_speedfight51
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz8_speedfight51
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz8_speedfight51
                                                            else:
                                                                jump los_luszcz8_speedfight51
                        
                        if tanya_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_potylice
                            $ luszcz_mana -= 7
                            "{i}*Łuszcz próbował wykonać atak wymierzony w potylicę*{/i}"
                            hide l_potylice
                            jump end_speedfight51

                        if tanya_stopy == 1 and tanya_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ luszcz_hp_now -= 1
                                $ tanya_karty -= 1
                                label los_tanya22_speedfight51:
                                    if tanya_karty == 4:
                                        $ tanya_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and tanya_skala == 0:
                                            $ tanya_skala = 1
                                            $ tanya_karty += 1
                                            jump los_tanya22_speedfight51
                                        else:
                                            if kostka == 2 and tanya_steeeeal == 0:
                                                $ tanya_steeeeal = 1
                                                $ tanya_karty += 1
                                                jump los_tanya22_speedfight51
                                            else:
                                                if kostka == 3 and tanya_drill == 0:
                                                    $ tanya_drill = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya22_speedfight51
                                                else:
                                                    if kostka == 4 and tanya_rece == 0:
                                                        $ tanya_rece = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya22_speedfight51
                                                    else:
                                                        if kostka == 5 and tanya_stopy == 0:
                                                            $ tanya_stopy = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya22_speedfight51
                                                        else:
                                                            if kostka == 6 and tanya_kolano == 0:
                                                                $ tanya_kolano = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya22_speedfight51
                                                            else:
                                                                if kostka == 7 and tanya_brzuch == 0:
                                                                    $ tanya_brzuch = 1
                                                                    $ tanya_karty += 1
                                                                    jump los_tanya22_speedfight51
                                                                else:
                                                                    if kostka == 8 and tanya_potylice == 0:
                                                                        $ tanya_potylice = 1
                                                                        $ tanya_karty += 1
                                                                        jump los_tanya22_speedfight51
                                                                    else:
                                                                        jump los_tanya22_speedfight51

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ tanya_mana -= 1
                                "{i}*Tanya kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_potylice
                                hide p_stopy
                                jump end_speedfight51
                        
                        if tanya_potylice == 1 and tanya_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ tanya_karty -= 1
                                label los_tanya23_speedfight51:
                                    if tanya_karty == 4:
                                        $ tanya_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and tanya_skala == 0:
                                            $ tanya_skala = 1
                                            $ tanya_karty += 1
                                            jump los_tanya23_speedfight51
                                        else:
                                            if kostka == 2 and tanya_steeeeal == 0:
                                                $ tanya_steeeeal = 1
                                                $ tanya_karty += 1
                                                jump los_tanya23_speedfight51
                                            else:
                                                if kostka == 3 and tanya_drill == 0:
                                                    $ tanya_drill = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya23_speedfight51
                                                else:
                                                    if kostka == 4 and tanya_rece == 0:
                                                        $ tanya_rece = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya23_speedfight51
                                                    else:
                                                        if kostka == 5 and tanya_stopy == 0:
                                                            $ tanya_stopy = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya23_speedfight51
                                                        else:
                                                            if kostka == 6 and tanya_kolano == 0:
                                                                $ tanya_kolano = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya23_speedfight51
                                                            else:
                                                                if kostka == 7 and tanya_brzuch == 0:
                                                                    $ tanya_brzuch = 1
                                                                    $ tanya_karty += 1
                                                                    jump los_tanya23_speedfight51
                                                                else:
                                                                    if kostka == 8 and tanya_potylice == 0:
                                                                        $ tanya_potylice = 1
                                                                        $ tanya_karty += 1
                                                                        jump los_tanya23_speedfight51
                                                                    else:
                                                                        jump los_tanya23_speedfight51

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ tanya_mana -= 1
                                "{i}*Tanya kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_potylice
                                hide p_potylice
                                jump end_speedfight51
                        
                        if tanya_kolano == 1 and tanya_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ tanya_shp_now -= 10
                                $ tanya_karty -= 1
                                label los_tanya24_speedfight51:
                                    if tanya_karty == 4:
                                        $ tanya_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and tanya_skala == 0:
                                            $ tanya_skala = 1
                                            $ tanya_karty += 1
                                            jump los_tanya24_speedfight51
                                        else:
                                            if kostka == 2 and tanya_steeeeal == 0:
                                                $ tanya_steeeeal = 1
                                                $ tanya_karty += 1
                                                jump los_tanya24_speedfight51
                                            else:
                                                if kostka == 3 and tanya_drill == 0:
                                                    $ tanya_drill = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya24_speedfight51
                                                else:
                                                    if kostka == 4 and tanya_rece == 0:
                                                        $ tanya_rece = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya24_speedfight51
                                                    else:
                                                        if kostka == 5 and tanya_stopy == 0:
                                                            $ tanya_stopy = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya24_speedfight51
                                                        else:
                                                            if kostka == 6 and tanya_kolano == 0:
                                                                $ tanya_kolano = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya24_speedfight51
                                                            else:
                                                                if kostka == 7 and tanya_brzuch == 0:
                                                                    $ tanya_brzuch = 1
                                                                    $ tanya_karty += 1
                                                                    jump los_tanya24_speedfight51
                                                                else:
                                                                    if kostka == 8 and tanya_potylice == 0:
                                                                        $ tanya_potylice = 1
                                                                        $ tanya_karty += 1
                                                                        jump los_tanya24_speedfight51
                                                                    else:
                                                                        jump los_tanya24_speedfight51

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ tanya_mana -= 3
                                "{i}*Tanya kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_potylice
                                hide p_kolano
                                jump end_speedfight51
                        
                        if tanya_brzuch == 1 and tanya_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ tanya_shp_now -= 17
                                $ tanya_karty -= 1
                                label los_tanya25_speedfight51:
                                    if tanya_karty == 4:
                                        $ tanya_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and tanya_skala == 0:
                                            $ tanya_skala = 1
                                            $ tanya_karty += 1
                                            jump los_tanya25_speedfight51
                                        else:
                                            if kostka == 2 and tanya_steeeeal == 0:
                                                $ tanya_steeeeal = 1
                                                $ tanya_karty += 1
                                                jump los_tanya25_speedfight51
                                            else:
                                                if kostka == 3 and tanya_drill == 0:
                                                    $ tanya_drill = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya25_speedfight51
                                                else:
                                                    if kostka == 4 and tanya_rece == 0:
                                                        $ tanya_rece = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya25_speedfight51
                                                    else:
                                                        if kostka == 5 and tanya_stopy == 0:
                                                            $ tanya_stopy = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya25_speedfight51
                                                        else:
                                                            if kostka == 6 and tanya_kolano == 0:
                                                                $ tanya_kolano = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya25_speedfight51
                                                            else:
                                                                if kostka == 7 and tanya_brzuch == 0:
                                                                    $ tanya_brzuch = 1
                                                                    $ tanya_karty += 1
                                                                    jump los_tanya25_speedfight51
                                                                else:
                                                                    if kostka == 8 and tanya_potylice == 0:
                                                                        $ tanya_potylice = 1
                                                                        $ tanya_karty += 1
                                                                        jump los_tanya25_speedfight51
                                                                    else:
                                                                        jump los_tanya25_speedfight51

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ tanya_mana -= 5
                                "{i}*Tanya kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_potylice
                                hide p_brzuch
                                jump end_speedfight51
                        
                        play sound "audio/sfx/potylice.mp3"
                        hide screen luszcz_karty_screen
                        show l_potylice
                        $ luszcz_mana -= 7
                        $ tanya_shp_now -= 10
                        "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"
                        hide l_potylice
                        jump end_speedfight51

                "{b}Czekaj{/b}":
                    hide screen luszcz_karty_screen
                    jump end_speedfight51

    label end_speedfight51:
        if luszcz_hp_now <= 0:
            hide screen tanya_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump przegranko_speedfight51
        
        if tanya_shp_now <= 0:
            hide screen tanya_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump wygranko_speedfight51
        
        if tanya_tarcza > 0:
            $ tanya_tarcza -= 1
        
        label ruch2_speedfight51:
            if tanya_drill == 1 and tanya_mana == 10:
                $ tanya_karty -= 1
                label los_tanya1_speedfight51:
                    if tanya_karty == 4:
                        $ tanya_drill = 2
                    else:
                        $ kostka = renpy.random.randint(1, 8)
                        if kostka == 1 and tanya_skala == 0:
                            $ tanya_skala = 1
                            $ tanya_karty += 1
                            jump los_tanya1_speedfight51
                        else:
                            if kostka == 2 and tanya_steeeeal == 0:
                                $ tanya_steeeeal = 1
                                $ tanya_karty += 1
                                jump los_tanya1_speedfight51
                            else:
                                if kostka == 3 and tanya_drill == 0:
                                    $ tanya_drill = 1
                                    $ tanya_karty += 1
                                    jump los_tanya1_speedfight51
                                else:
                                    if kostka == 4 and tanya_rece == 0:
                                        $ tanya_rece = 1
                                        $ tanya_karty += 1
                                        jump los_tanya1_speedfight51
                                    else:
                                        if kostka == 5 and tanya_stopy == 0:
                                            $ tanya_stopy = 1
                                            $ tanya_karty += 1
                                            jump los_tanya1_speedfight51
                                        else:
                                            if kostka == 6 and tanya_kolano == 0:
                                                $ tanya_kolano = 1
                                                $ tanya_karty += 1
                                                jump los_tanya1_speedfight51
                                            else:
                                                if kostka == 7 and tanya_brzuch == 0:
                                                    $ tanya_brzuch = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya1_speedfight51
                                                else:
                                                    if kostka == 8 and tanya_potylice == 0:
                                                        $ tanya_potylice = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya1_speedfight51
                                                    else:
                                                        jump los_tanya1_speedfight51
                $ tanya_zrodelko += 1
                $ tanya_mana -= 10
                play sound "audio/sfx/drill.mp3"
                show p_drill
                "{i}*Tanya użyła umięjetności ”Drill, baby, drill”*{/i}"
                hide p_drill
                jump start_speedfight51

            if tanya_potylice == 1 and tanya_mana >= 7:
                if tanya_mana == 10:
                    $ tanya_karty -= 1
                    label los_tanya67_speedfight51:
                        if tanya_karty == 4:
                            $ tanya_potylice = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and tanya_skala == 0:
                                $ tanya_skala = 1
                                $ tanya_karty += 1
                                jump los_tanya67_speedfight51
                            else:
                                if kostka == 2 and tanya_steeeeal == 0:
                                    $ tanya_steeeeal = 1
                                    $ tanya_karty += 1
                                    jump los_tanya67_speedfight51
                                else:
                                    if kostka == 3 and tanya_drill == 0:
                                        $ tanya_drill = 1
                                        $ tanya_karty += 1
                                        jump los_tanya67_speedfight51
                                    else:
                                        if kostka == 4 and tanya_rece == 0:
                                            $ tanya_rece = 1
                                            $ tanya_karty += 1
                                            jump los_tanya67_speedfight51
                                        else:
                                            if kostka == 5 and tanya_stopy == 0:
                                                $ tanya_stopy = 1
                                                $ tanya_karty += 1
                                                jump los_tanya67_speedfight51
                                            else:
                                                if kostka == 6 and tanya_kolano == 0:
                                                    $ tanya_kolano = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya67_speedfight51
                                                else:
                                                    if kostka == 7 and tanya_brzuch == 0:
                                                        $ tanya_brzuch = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya67_speedfight51
                                                    else:
                                                        if kostka == 8 and tanya_potylice == 0:
                                                            $ tanya_potylice = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya67_speedfight51
                                                        else:
                                                            jump los_tanya67_speedfight51

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_potylice
                        $ tanya_mana -= 7
                        "{i}*Tanya próbowała wykonać atak wymierzony w potylicę*{/i}"
                        hide p_potylice
                        jump start_speedfight51

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/potylice.mp3"
                        show p_potylice
                        $ tanya_mana -= 7
                        $ luszcz_hp_now -= 10
                        "{i}*Tanya wykonuje atak wymierzony w potylicę*{/i}"
                        hide p_potylice

                        jump start_speedfight51
                    else:
                        play sound "audio/sfx/potylice.mp3"
                        show p_potylice
                        $ tanya_mana -= 7
                        "{i}*Tanya wykonuje atak wymierzony w potylicę*{/i}"
                        show screen luszcz_karty_screen
                        label potylice1_speedfight51:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight51
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz85_speedfight51:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz85_speedfight51
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz85_speedfight51
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz85_speedfight51
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz85_speedfight51
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz85_speedfight51
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz85_speedfight51
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz85_speedfight51
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz85_speedfight51
                                                                            else:
                                                                                jump los_luszcz85_speedfight51

                                        $ tanya_shp_now -= 1

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_potylice
                                        jump start_speedfight51
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight51
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz86_speedfight51:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz86_speedfight51
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz86_speedfight51
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz86_speedfight51
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz86_speedfight51
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz86_speedfight51
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz86_speedfight51
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz86_speedfight51
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz86_speedfight51
                                                                            else:
                                                                                jump los_luszcz86_speedfight51

                                        $ luszcz_hp_now -= 10

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_potylice
                                        jump start_speedfight51

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight51
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz87_speedfight51:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz87_speedfight51
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz87_speedfight51
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz87_speedfight51
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz87_speedfight51
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz87_speedfight51
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz87_speedfight51
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz87_speedfight51
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz87_speedfight51
                                                                            else:
                                                                                jump los_luszcz87_speedfight51

                                        $ luszcz_hp_now -= 17
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_potylice
                                        jump start_speedfight51
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight51
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz88_speedfight51:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz88_speedfight51
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz88_speedfight51
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz88_speedfight51
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz88_speedfight51
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz88_speedfight51
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz88_speedfight51
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz88_speedfight51
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz88_speedfight51
                                                                            else:
                                                                                jump los_luszcz88_speedfight51
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_potylice
                                        jump start_speedfight51

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/potylice.mp3"
                                    $ luszcz_hp_now -= 10
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_potylice

                                    jump start_speedfight51
                
                else:
                    if tanya_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if tanya_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ tanya_karty -= 1
                        label los_tanya68_speedfight51:
                            if tanya_karty == 4:
                                $ tanya_potylice = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and tanya_skala == 0:
                                    $ tanya_skala = 1
                                    $ tanya_karty += 1
                                    jump los_tanya68_speedfight51
                                else:
                                    if kostka == 2 and tanya_steeeeal == 0:
                                        $ tanya_steeeeal = 1
                                        $ tanya_karty += 1
                                        jump los_tanya68_speedfight51
                                    else:
                                        if kostka == 3 and tanya_drill == 0:
                                            $ tanya_drill = 1
                                            $ tanya_karty += 1
                                            jump los_tanya68_speedfight51
                                        else:
                                            if kostka == 4 and tanya_rece == 0:
                                                $ tanya_rece = 1
                                                $ tanya_karty += 1
                                                jump los_tanya68_speedfight51
                                            else:
                                                if kostka == 5 and tanya_stopy == 0:
                                                    $ tanya_stopy = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya68_speedfight51
                                                else:
                                                    if kostka == 6 and tanya_kolano == 0:
                                                        $ tanya_kolano = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya68_speedfight51
                                                    else:
                                                        if kostka == 7 and tanya_brzuch == 0:
                                                            $ tanya_brzuch = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya68_speedfight51
                                                        else:
                                                            if kostka == 8 and tanya_potylice == 0:
                                                                $ tanya_potylice = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya68_speedfight51
                                                            else:
                                                                jump los_tanya68_speedfight51

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_potylice
                            $ tanya_mana -= 7
                            "{i}*Tanya próbowała wykonać atak wymierzony w potylicę*{/i}"
                            hide p_potylice
                            jump start_speedfight51

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/potylice.mp3"
                            show p_potylice
                            $ tanya_mana -= 7
                            $ luszcz_hp_now -= 10
                            "{i}*Tanya wykonuje atak wymierzony w potylicę*{/i}"
                            hide p_potylice

                            jump start_speedfight51
                        else:
                            play sound "audio/sfx/potylice.mp3"
                            show p_potylice
                            $ tanya_mana -= 7
                            "{i}*Tanya wykonuje atak wymierzony w potylicę*{/i}"
                            show screen luszcz_karty_screen
                            label potylice2_speedfight51:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight51
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz95_speedfight51:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz95_speedfight51
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz95_speedfight51
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz95_speedfight51
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz95_speedfight51
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz95_speedfight51
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz95_speedfight51
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz95_speedfight51
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz95_speedfight51
                                                                                else:
                                                                                    jump los_luszcz95_speedfight51

                                            $ tanya_shp_now -= 1

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_potylice
                                            jump start_speedfight51
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight51
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz96_speedfight51:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz96_speedfight51
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz96_speedfight51
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz96_speedfight51
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz96_speedfight51
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz96_speedfight51
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz96_speedfight51
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz96_speedfight51
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz96_speedfight51
                                                                                else:
                                                                                    jump los_luszcz96_speedfight51

                                            $ luszcz_hp_now -= 10

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_potylice
                                            jump start_speedfight51

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight51
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz97_speedfight51:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz97_speedfight51
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz97_speedfight51
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz97_speedfight51
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz97_speedfight51
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz97_speedfight51
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz97_speedfight51
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz97_speedfight51
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz97_speedfight51
                                                                                else:
                                                                                    jump los_luszcz97_speedfight51

                                            $ luszcz_hp_now -= 17
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_potylice
                                            jump start_speedfight51
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight51
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz98_speedfight51:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz98_speedfight51
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz98_speedfight51
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz98_speedfight51
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz98_speedfight51
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz98_speedfight51
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz98_speedfight51
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz98_speedfight51
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz98_speedfight51
                                                                                else:
                                                                                    jump los_luszcz98_speedfight51
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_potylice
                                            jump start_speedfight51

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/potylice.mp3"
                                        $ luszcz_hp_now -= 10
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_potylice

                                        jump start_speedfight51

            if tanya_brzuch == 1 and tanya_mana >= 5:
                if tanya_mana == 10:
                    $ tanya_karty -= 1
                    label los_tanya31_speedfight51:
                        if tanya_karty == 4:
                            $ tanya_brzuch = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and tanya_skala == 0:
                                $ tanya_skala = 1
                                $ tanya_karty += 1
                                jump los_tanya31_speedfight51
                            else:
                                if kostka == 2 and tanya_steeeeal == 0:
                                    $ tanya_steeeeal = 1
                                    $ tanya_karty += 1
                                    jump los_tanya31_speedfight51
                                else:
                                    if kostka == 3 and tanya_drill == 0:
                                        $ tanya_drill = 1
                                        $ tanya_karty += 1
                                        jump los_tanya31_speedfight51
                                    else:
                                        if kostka == 4 and tanya_rece == 0:
                                            $ tanya_rece = 1
                                            $ tanya_karty += 1
                                            jump los_tanya31_speedfight51
                                        else:
                                            if kostka == 5 and tanya_stopy == 0:
                                                $ tanya_stopy = 1
                                                $ tanya_karty += 1
                                                jump los_tanya31_speedfight51
                                            else:
                                                if kostka == 6 and tanya_kolano == 0:
                                                    $ tanya_kolano = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya31_speedfight51
                                                else:
                                                    if kostka == 7 and tanya_brzuch == 0:
                                                        $ tanya_brzuch = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya31_speedfight51
                                                    else:
                                                        if kostka == 8 and tanya_potylice == 0:
                                                            $ tanya_potylice = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya31_speedfight51
                                                        else:
                                                            jump los_tanya31_speedfight51

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_brzuch
                        $ tanya_mana -= 5
                        "{i}*Tanya próbowała wykonać atak wymierzony w brzuch*{/i}"
                        hide p_brzuch
                        jump start_speedfight51

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/brzuch.mp3"
                        show p_brzuch
                        $ tanya_mana -= 5
                        $ luszcz_hp_now -= 7
                        "{i}*Tanya wykonuje atak wymierzony w brzuch*{/i}"
                        hide p_brzuch

                        jump start_speedfight51
                    else:
                        play sound "audio/sfx/brzuch.mp3"
                        show p_brzuch
                        $ tanya_mana -= 5
                        "{i}*Tanya wykonuje atak wymierzony w brzuch*{/i}"
                        show screen luszcz_karty_screen
                        label brzuch1_speedfight51:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight51
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz41_speedfight51:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz41_speedfight51
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz41_speedfight51
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz41_speedfight51
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz41_speedfight51
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz41_speedfight51
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz41_speedfight51
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz41_speedfight51
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz41_speedfight51
                                                                            else:
                                                                                jump los_luszcz41_speedfight51

                                        $ luszcz_hp_now -= 7

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_brzuch
                                        jump start_speedfight51
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight51
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz42_speedfight51:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz42_speedfight51
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz42_speedfight51
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz42_speedfight51
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz42_speedfight51
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz42_speedfight51
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz42_speedfight51
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz42_speedfight51
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz42_speedfight51
                                                                            else:
                                                                                jump los_luszcz42_speedfight51

                                        $ luszcz_hp_now -= 11

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_brzuch
                                        jump start_speedfight51

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight51
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz43_speedfight51:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz43_speedfight51
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz43_speedfight51
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz43_speedfight51
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz43_speedfight51
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz43_speedfight51
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz43_speedfight51
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz43_speedfight51
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz43_speedfight51
                                                                            else:
                                                                                jump los_luszcz43_speedfight51
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_brzuch
                                        jump start_speedfight51
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight51
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz44_speedfight51:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz44_speedfight51
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz44_speedfight51
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz44_speedfight51
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz44_speedfight51
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz44_speedfight51
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz44_speedfight51
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz44_speedfight51
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz44_speedfight51
                                                                            else:
                                                                                jump los_luszcz44_speedfight51

                                        $ tanya_shp_now -= 10
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_brzuch
                                        jump start_speedfight51

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/brzuch.mp3"
                                    $ luszcz_hp_now -= 7
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_brzuch

                                    jump start_speedfight51
                
                else:
                    if tanya_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if tanya_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ tanya_karty -= 1
                        label los_tanya32_speedfight51:
                            if tanya_karty == 4:
                                $ tanya_brzuch = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and tanya_skala == 0:
                                    $ tanya_skala = 1
                                    $ tanya_karty += 1
                                    jump los_tanya32_speedfight51
                                else:
                                    if kostka == 2 and tanya_steeeeal == 0:
                                        $ tanya_steeeeal = 1
                                        $ tanya_karty += 1
                                        jump los_tanya32_speedfight51
                                    else:
                                        if kostka == 3 and tanya_drill == 0:
                                            $ tanya_drill = 1
                                            $ tanya_karty += 1
                                            jump los_tanya32_speedfight51
                                        else:
                                            if kostka == 4 and tanya_rece == 0:
                                                $ tanya_rece = 1
                                                $ tanya_karty += 1
                                                jump los_tanya32_speedfight51
                                            else:
                                                if kostka == 5 and tanya_stopy == 0:
                                                    $ tanya_stopy = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya32_speedfight51
                                                else:
                                                    if kostka == 6 and tanya_kolano == 0:
                                                        $ tanya_kolano = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya32_speedfight51
                                                    else:
                                                        if kostka == 7 and tanya_brzuch == 0:
                                                            $ tanya_brzuch = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya32_speedfight51
                                                        else:
                                                            if kostka == 8 and tanya_potylice == 0:
                                                                $ tanya_potylice = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya32_speedfight51
                                                            else:
                                                                jump los_tanya32_speedfight51

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_brzuch
                            $ tanya_mana -= 5
                            "{i}*Tanya próbowała wykonać atak wymierzony w brzuch*{/i}"
                            hide p_brzuch
                            jump start_speedfight51

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/brzuch.mp3"
                            show p_brzuch
                            $ tanya_mana -= 5
                            $ luszcz_hp_now -= 7
                            "{i}*Tanya wykonuje atak wymierzony w brzuch*{/i}"
                            hide p_brzuch

                            jump start_speedfight51
                        else:
                            play sound "audio/sfx/brzuch.mp3"
                            show p_brzuch
                            $ tanya_mana -= 5
                            "{i}*Tanya wykonuje atak wymierzony w brzuch*{/i}"
                            show screen luszcz_karty_screen
                            label brzuch2_speedfight51:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight51
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz51_speedfight51:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz51_speedfight51
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz51_speedfight51
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz51_speedfight51
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz51_speedfight51
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz51_speedfight51
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz51_speedfight51
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz51_speedfight51
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz51_speedfight51
                                                                                else:
                                                                                    jump los_luszcz51_speedfight51

                                            $ luszcz_hp_now -= 7

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_brzuch
                                            jump start_speedfight51
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight51
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz52_speedfight51:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz52_speedfight51
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz52_speedfight51
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz52_speedfight51
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz52_speedfight51
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz52_speedfight51
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz52_speedfight51
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz52_speedfight51
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz52_speedfight51
                                                                                else:
                                                                                    jump los_luszcz52_speedfight51

                                            $ luszcz_hp_now -= 11

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_brzuch
                                            jump start_speedfight51

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight51
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz53_speedfight51:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz53_speedfight51
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz53_speedfight51
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz53_speedfight51
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz53_speedfight51
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz53_speedfight51
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz53_speedfight51
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz53_speedfight51
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz53_speedfight51
                                                                                else:
                                                                                    jump los_luszcz53_speedfight51
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_brzuch
                                            jump start_speedfight51
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight51
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz54_speedfight51:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz54_speedfight51
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz54_speedfight51
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz54_speedfight51
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz54_speedfight51
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz54_speedfight51
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz54_speedfight51
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz54_speedfight51
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz54_speedfight51
                                                                                else:
                                                                                    jump los_luszcz54_speedfight51

                                            $ tanya_shp_now -= 10
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_brzuch
                                            jump start_speedfight51

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/brzuch.mp3"
                                        $ luszcz_hp_now -= 7
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_brzuch

                                        jump start_speedfight51

            if tanya_rece == 1 and tanya_mana >= 8 and tanya_shp_now + 6 <= tanya_shp:
                if tanya_mana == 10:
                    $ tanya_karty -= 1
                    label los_tanya6_speedfight51:
                        if tanya_karty == 4:
                            $ tanya_rece = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and tanya_skala == 0:
                                $ tanya_skala = 1
                                $ tanya_karty += 1
                                jump los_tanya6_speedfight51
                            else:
                                if kostka == 2 and tanya_steeeeal == 0:
                                    $ tanya_steeeeal = 1
                                    $ tanya_karty += 1
                                    jump los_tanya6_speedfight51
                                else:
                                    if kostka == 3 and tanya_drill == 0:
                                        $ tanya_drill = 1
                                        $ tanya_karty += 1
                                        jump los_tanya6_speedfight51
                                    else:
                                        if kostka == 4 and tanya_rece == 0:
                                            $ tanya_rece = 1
                                            $ tanya_karty += 1
                                            jump los_tanya6_speedfight51
                                        else:
                                            if kostka == 5 and tanya_stopy == 0:
                                                $ tanya_stopy = 1
                                                $ tanya_karty += 1
                                                jump los_tanya6_speedfight51
                                            else:
                                                if kostka == 6 and tanya_kolano == 0:
                                                    $ tanya_kolano = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya6_speedfight51
                                                else:
                                                    if kostka == 7 and tanya_brzuch == 0:
                                                        $ tanya_brzuch = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya6_speedfight51
                                                    else:
                                                        if kostka == 8 and tanya_potylice == 0:
                                                            $ tanya_potylice = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya6_speedfight51
                                                        else:
                                                            jump los_tanya6_speedfight51

                    if tanya_shp_now + 4 > tanya_shp:
                        $ tanya_shp_now = tanya_shp
                    else:
                        $ tanya_shp_now += 4
                    $ tanya_mana -= 8
                    play sound "audio/sfx/heal.mp3"
                    show p_rece
                    "{i}*Tanya użyła umięjetności ”Ręce, które leczą”*{/i}"
                    hide p_rece
                    jump start_speedfight51
                
                else:
                    if tanya_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if tanya_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ tanya_karty -= 1
                        label los_tanya7_speedfight51:
                            if tanya_karty == 4:
                                $ tanya_rece = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and tanya_skala == 0:
                                    $ tanya_skala = 1
                                    $ tanya_karty += 1
                                    jump los_tanya7_speedfight51
                                else:
                                    if kostka == 2 and tanya_steeeeal == 0:
                                        $ tanya_steeeeal = 1
                                        $ tanya_karty += 1
                                        jump los_tanya7_speedfight51
                                    else:
                                        if kostka == 3 and tanya_drill == 0:
                                            $ tanya_drill = 1
                                            $ tanya_karty += 1
                                            jump los_tanya7_speedfight51
                                        else:
                                            if kostka == 4 and tanya_rece == 0:
                                                $ tanya_rece = 1
                                                $ tanya_karty += 1
                                                jump los_tanya7_speedfight51
                                            else:
                                                if kostka == 5 and tanya_stopy == 0:
                                                    $ tanya_stopy = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya7_speedfight51
                                                else:
                                                    if kostka == 6 and tanya_kolano == 0:
                                                        $ tanya_kolano = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya7_speedfight51
                                                    else:
                                                        if kostka == 7 and tanya_brzuch == 0:
                                                            $ tanya_brzuch = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya7_speedfight51
                                                        else:
                                                            if kostka == 8 and tanya_potylice == 0:
                                                                $ tanya_potylice = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya7_speedfight51
                                                            else:
                                                                jump los_tanya7_speedfight51
                        if tanya_shp_now + 4 > tanya_shp:
                            $ tanya_shp_now = tanya_shp
                        else:
                            $ tanya_shp_now += 4
                        $ tanya_mana -= 8
                        play sound "audio/sfx/heal.mp3"
                        show p_rece
                        "{i}*Tanya użyła umięjetności ”Ręce, które leczą”*{/i}"
                        hide p_rece
                        jump start_speedfight51

            if tanya_kolano == 1 and tanya_mana >= 3:
                if tanya_mana == 10:
                    $ tanya_karty -= 1
                    label los_tanya26_speedfight51:
                        if tanya_karty == 4:
                            $ tanya_kolano = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and tanya_skala == 0:
                                $ tanya_skala = 1
                                $ tanya_karty += 1
                                jump los_tanya26_speedfight51
                            else:
                                if kostka == 2 and tanya_steeeeal == 0:
                                    $ tanya_steeeeal = 1
                                    $ tanya_karty += 1
                                    jump los_tanya26_speedfight51
                                else:
                                    if kostka == 3 and tanya_drill == 0:
                                        $ tanya_drill = 1
                                        $ tanya_karty += 1
                                        jump los_tanya26_speedfight51
                                    else:
                                        if kostka == 4 and tanya_rece == 0:
                                            $ tanya_rece = 1
                                            $ tanya_karty += 1
                                            jump los_tanya26_speedfight51
                                        else:
                                            if kostka == 5 and tanya_stopy == 0:
                                                $ tanya_stopy = 1
                                                $ tanya_karty += 1
                                                jump los_tanya26_speedfight51
                                            else:
                                                if kostka == 6 and tanya_kolano == 0:
                                                    $ tanya_kolano = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya26_speedfight51
                                                else:
                                                    if kostka == 7 and tanya_brzuch == 0:
                                                        $ tanya_brzuch = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya26_speedfight51
                                                    else:
                                                        if kostka == 8 and tanya_potylice == 0:
                                                            $ tanya_potylice = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya26_speedfight51
                                                        else:
                                                            jump los_tanya26_speedfight51

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_kolano
                        $ tanya_mana -= 3
                        "{i}*Tanya próbowała wykonać atak wymierzony w kolano*{/i}"
                        hide p_kolano
                        jump start_speedfight51

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/kolano.mp3"
                        show p_kolano
                        $ tanya_mana -= 3
                        $ luszcz_hp_now -= 4
                        "{i}*Tanya wykonuje atak wymierzony w kolano*{/i}"
                        hide p_kolano

                        jump start_speedfight51
                    else:
                        play sound "audio/sfx/kolano.mp3"
                        show p_kolano
                        $ tanya_mana -= 3
                        "{i}*Tanya wykonuje atak wymierzony w kolano*{/i}"
                        show screen luszcz_karty_screen
                        label kolano1_speedfight51:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight51
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz103_speedfight51:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz103_speedfight51
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz103_speedfight51
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz103_speedfight51
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz103_speedfight51
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz103_speedfight51
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz103_speedfight51
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz103_speedfight51
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz103_speedfight51
                                                                            else:
                                                                                jump los_luszcz103_speedfight51

                                        $ luszcz_hp_now -= 5

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_kolano
                                        jump start_speedfight51
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight51
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz104_speedfight51:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz104_speedfight51
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz104_speedfight51
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz104_speedfight51
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz104_speedfight51
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz104_speedfight51
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz104_speedfight51
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz104_speedfight51
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz104_speedfight51
                                                                            else:
                                                                                jump los_luszcz104_speedfight51

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_kolano
                                        jump start_speedfight51

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight51
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz105_speedfight51:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz105_speedfight51
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz105_speedfight51
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz105_speedfight51
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz105_speedfight51
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz105_speedfight51
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz105_speedfight51
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz105_speedfight51
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz105_speedfight51
                                                                            else:
                                                                                jump los_luszcz105_speedfight51

                                        $ tanya_shp_now -= 7
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_kolano
                                        jump start_speedfight51
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight51
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz106_speedfight51:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz106_speedfight51
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz106_speedfight51
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz106_speedfight51
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz106_speedfight51
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz106_speedfight51
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz106_speedfight51
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz106_speedfight51
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz106_speedfight51
                                                                            else:
                                                                                jump los_luszcz106_speedfight51

                                        $ luszcz_hp_now -= 4
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_kolano
                                        jump start_speedfight51

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/kolano.mp3"
                                    $ luszcz_hp_now -= 4
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_kolano

                                    jump start_speedfight51
                
                else:
                    if tanya_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if tanya_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ tanya_karty -= 1
                        label los_tanya27_speedfight51:
                            if tanya_karty == 4:
                                $ tanya_kolano = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and tanya_skala == 0:
                                    $ tanya_skala = 1
                                    $ tanya_karty += 1
                                    jump los_tanya27_speedfight51
                                else:
                                    if kostka == 2 and tanya_steeeeal == 0:
                                        $ tanya_steeeeal = 1
                                        $ tanya_karty += 1
                                        jump los_tanya27_speedfight51
                                    else:
                                        if kostka == 3 and tanya_drill == 0:
                                            $ tanya_drill = 1
                                            $ tanya_karty += 1
                                            jump los_tanya27_speedfight51
                                        else:
                                            if kostka == 4 and tanya_rece == 0:
                                                $ tanya_rece = 1
                                                $ tanya_karty += 1
                                                jump los_tanya27_speedfight51
                                            else:
                                                if kostka == 5 and tanya_stopy == 0:
                                                    $ tanya_stopy = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya27_speedfight51
                                                else:
                                                    if kostka == 6 and tanya_kolano == 0:
                                                        $ tanya_kolano = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya27_speedfight51
                                                    else:
                                                        if kostka == 7 and tanya_brzuch == 0:
                                                            $ tanya_brzuch = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya27_speedfight51
                                                        else:
                                                            if kostka == 8 and tanya_potylice == 0:
                                                                $ tanya_potylice = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya27_speedfight51
                                                            else:
                                                                jump los_tanya27_speedfight51

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_kolano
                            $ tanya_mana -= 3
                            "{i}*Tanya próbowała wykonać atak wymierzony w kolano*{/i}"
                            hide p_kolano
                            jump start_speedfight51

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/kolano.mp3"
                            show p_kolano
                            $ tanya_mana -= 3
                            $ luszcz_hp_now -= 4
                            "{i}*Tanya wykonuje atak wymierzony w kolano*{/i}"
                            hide p_kolano

                            jump start_speedfight51
                        else:
                            play sound "audio/sfx/kolano.mp3"
                            show p_kolano
                            $ tanya_mana -= 3
                            "{i}*Tanya wykonuje atak wymierzony w kolano*{/i}"
                            show screen luszcz_karty_screen
                            label kolano2_speedfight51:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight51
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz30_speedfight51:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz30_speedfight51
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz30_speedfight51
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz30_speedfight51
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz30_speedfight51
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz30_speedfight51
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz30_speedfight51
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz30_speedfight51
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz30_speedfight51
                                                                                else:
                                                                                    jump los_luszcz30_speedfight51

                                            $ luszcz_hp_now -= 5

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_kolano
                                            jump start_speedfight51
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight51
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz31_speedfight51:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz31_speedfight51
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz31_speedfight51
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz31_speedfight51
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz31_speedfight51
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz31_speedfight51
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz31_speedfight51
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz31_speedfight51
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz31_speedfight51
                                                                                else:
                                                                                    jump los_luszcz31_speedfight51

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_kolano
                                            jump start_speedfight51

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight51
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz32_speedfight51:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz32_speedfight51
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz32_speedfight51
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz32_speedfight51
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz32_speedfight51
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz32_speedfight51
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz32_speedfight51
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz32_speedfight51
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz32_speedfight51
                                                                                else:
                                                                                    jump los_luszcz32_speedfight51

                                            $ tanya_shp_now -= 7
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_kolano
                                            jump start_speedfight51
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight51
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz33_speedfight51:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz33_speedfight51
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz33_speedfight51
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz33_speedfight51
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz33_speedfight51
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz33_speedfight51
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz33_speedfight51
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz33_speedfight51
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz33_speedfight51
                                                                                else:
                                                                                    jump los_luszcz33_speedfight51

                                            $ luszcz_hp_now -= 4
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_kolano
                                            jump start_speedfight51

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/kolano.mp3"
                                        $ luszcz_hp_now -= 4
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_kolano

                                        jump start_speedfight51

            if tanya_steeeeal == 1 and tanya_mana >= 3 and luszcz_mana >= 2:
                if tanya_mana == 10:
                    $ tanya_karty -= 1
                    label los_tanya4_speedfight51:
                        if tanya_karty == 4:
                            $ tanya_steeeeal = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and tanya_skala == 0:
                                $ tanya_skala = 1
                                $ tanya_karty += 1
                                jump los_tanya4_speedfight51
                            else:
                                if kostka == 2 and tanya_steeeeal == 0:
                                    $ tanya_steeeeal = 1
                                    $ tanya_karty += 1
                                    jump los_tanya4_speedfight51
                                else:
                                    if kostka == 3 and tanya_drill == 0:
                                        $ tanya_drill = 1
                                        $ tanya_karty += 1
                                        jump los_tanya4_speedfight51
                                    else:
                                        if kostka == 4 and tanya_rece == 0:
                                            $ tanya_rece = 1
                                            $ tanya_karty += 1
                                            jump los_tanya4_speedfight51
                                        else:
                                            if kostka == 5 and tanya_stopy == 0:
                                                $ tanya_stopy = 1
                                                $ tanya_karty += 1
                                                jump los_tanya4_speedfight51
                                            else:
                                                if kostka == 6 and tanya_kolano == 0:
                                                    $ tanya_kolano = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya4_speedfight51
                                                else:
                                                    if kostka == 7 and tanya_brzuch == 0:
                                                        $ tanya_brzuch = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya4_speedfight51
                                                    else:
                                                        if kostka == 8 and tanya_potylice == 0:
                                                            $ tanya_potylice = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya4_speedfight51
                                                        else:
                                                            jump los_tanya4_speedfight51

                    if tanya_mana + luszcz_mana // 2 <= 10:
                        $ tanya_mana = tanya_mana + luszcz_mana // 2
                    else:
                        $ tanya_mana = 10
                    
                    $ luszcz_mana = luszcz_mana // 2
                    $ tanya_mana -= 3
                    play sound "audio/sfx/steal.mp3"
                    show p_steeeeal
                    "{i}*Tanya użyła umięjetności ”Steeeeal”*{/i}"
                    hide p_steeeeal
                    jump start_speedfight51
                
                else:
                    if tanya_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if tanya_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ tanya_karty -= 1
                        label los_tanya5_speedfight51:
                            if tanya_karty == 4:
                                $ tanya_steeeeal = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and tanya_skala == 0:
                                    $ tanya_skala = 1
                                    $ tanya_karty += 1
                                    jump los_tanya5_speedfight51
                                else:
                                    if kostka == 2 and tanya_steeeeal == 0:
                                        $ tanya_steeeeal = 1
                                        $ tanya_karty += 1
                                        jump los_tanya5_speedfight51
                                    else:
                                        if kostka == 3 and tanya_drill == 0:
                                            $ tanya_drill = 1
                                            $ tanya_karty += 1
                                            jump los_tanya5_speedfight51
                                        else:
                                            if kostka == 4 and tanya_rece == 0:
                                                $ tanya_rece = 1
                                                $ tanya_karty += 1
                                                jump los_tanya5_speedfight51
                                            else:
                                                if kostka == 5 and tanya_stopy == 0:
                                                    $ tanya_stopy = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya5_speedfight51
                                                else:
                                                    if kostka == 6 and tanya_kolano == 0:
                                                        $ tanya_kolano = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya5_speedfight51
                                                    else:
                                                        if kostka == 7 and tanya_brzuch == 0:
                                                            $ tanya_brzuch = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya5_speedfight51
                                                        else:
                                                            if kostka == 8 and tanya_potylice == 0:
                                                                $ tanya_potylice = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya5_speedfight51
                                                            else:
                                                                jump los_tanya5_speedfight51
                        if tanya_mana + luszcz_mana // 2 <= 10:
                            $ tanya_mana = tanya_mana + luszcz_mana // 2
                        else:
                            $ tanya_mana = 10
                        
                        $ luszcz_mana = luszcz_mana // 2
                        $ tanya_mana -= 3
                        play sound "audio/sfx/steal.mp3"
                        show p_steeeeal
                        "{i}*Tanya użyła umięjetności ”Steeeeal”*{/i}"
                        hide p_steeeeal
                        jump start_speedfight51
            
            if tanya_stopy == 1 and tanya_mana >= 1:
                if tanya_mana == 10:
                    $ tanya_karty -= 1
                    label los_tanya8_speedfight51:
                        if tanya_karty == 4:
                            $ tanya_stopy = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and tanya_skala == 0:
                                $ tanya_skala = 1
                                $ tanya_karty += 1
                                jump los_tanya8_speedfight51
                            else:
                                if kostka == 2 and tanya_steeeeal == 0:
                                    $ tanya_steeeeal = 1
                                    $ tanya_karty += 1
                                    jump los_tanya8_speedfight51
                                else:
                                    if kostka == 3 and tanya_drill == 0:
                                        $ tanya_drill = 1
                                        $ tanya_karty += 1
                                        jump los_tanya8_speedfight51
                                    else:
                                        if kostka == 4 and tanya_rece == 0:
                                            $ tanya_rece = 1
                                            $ tanya_karty += 1
                                            jump los_tanya8_speedfight51
                                        else:
                                            if kostka == 5 and tanya_stopy == 0:
                                                $ tanya_stopy = 1
                                                $ tanya_karty += 1
                                                jump los_tanya8_speedfight51
                                            else:
                                                if kostka == 6 and tanya_kolano == 0:
                                                    $ tanya_kolano = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya8_speedfight51
                                                else:
                                                    if kostka == 7 and tanya_brzuch == 0:
                                                        $ tanya_brzuch = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya8_speedfight51
                                                    else:
                                                        if kostka == 8 and tanya_potylice == 0:
                                                            $ tanya_potylice = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya8_speedfight51
                                                        else:
                                                            jump los_tanya8_speedfight51

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_stopy
                        $ tanya_mana -= 1
                        "{i}*Tanya próbowała wykonać atak wymierzony w stopy*{/i}"
                        hide p_stopy
                        jump start_speedfight51

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/stopy.mp3"
                        show p_stopy
                        $ tanya_mana -= 1
                        $ luszcz_hp_now -= 1
                        "{i}*Tanya wykonuje atak wymierzony w stopy*{/i}"
                        hide p_stopy

                        jump start_speedfight51
                    else:
                        play sound "audio/sfx/stopy.mp3"
                        show p_stopy
                        $ tanya_mana -= 1
                        "{i}*Tanya wykonuje atak wymierzony w stopy*{/i}"
                        show screen luszcz_karty_screen
                        label stopy1_speedfight51:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight51
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz9_speedfight51:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz9_speedfight51
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz9_speedfight51
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz9_speedfight51
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz9_speedfight51
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz9_speedfight51
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz9_speedfight51
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz9_speedfight51
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz9_speedfight51
                                                                            else:
                                                                                jump los_luszcz9_speedfight51

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_stopy
                                        jump start_speedfight51
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight51
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz10_speedfight51:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz10_speedfight51
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz10_speedfight51
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz10_speedfight51
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz10_speedfight51
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz10_speedfight51
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz10_speedfight51
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz10_speedfight51
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz10_speedfight51
                                                                            else:
                                                                                jump los_luszcz10_speedfight51

                                        $ tanya_shp_now -= 4

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_stopy
                                        jump start_speedfight51

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight51
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz11_speedfight51:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz11_speedfight51
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz11_speedfight51
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz11_speedfight51
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz11_speedfight51
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz11_speedfight51
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz11_speedfight51
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz11_speedfight51
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz11_speedfight51
                                                                            else:
                                                                                jump los_luszcz11_speedfight51

                                        $ luszcz_hp_now -= 1
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_stopy
                                        jump start_speedfight51
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight51
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz12_speedfight51:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz12_speedfight51
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz12_speedfight51
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz12_speedfight51
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz12_speedfight51
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz12_speedfight51
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz12_speedfight51
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz12_speedfight51
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz12_speedfight51
                                                                            else:
                                                                                jump los_luszcz12_speedfight51

                                        $ luszcz_hp_now -= 11
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_stopy
                                        jump start_speedfight51

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/stopy.mp3"
                                    $ luszcz_hp_now -= 1
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_stopy

                                    jump start_speedfight51
                
                else:
                    if tanya_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if tanya_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ tanya_karty -= 1
                        label los_tanya9_speedfight51:
                            if tanya_karty == 4:
                                $ tanya_stopy = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and tanya_skala == 0:
                                    $ tanya_skala = 1
                                    $ tanya_karty += 1
                                    jump los_tanya9_speedfight51
                                else:
                                    if kostka == 2 and tanya_steeeeal == 0:
                                        $ tanya_steeeeal = 1
                                        $ tanya_karty += 1
                                        jump los_tanya9_speedfight51
                                    else:
                                        if kostka == 3 and tanya_drill == 0:
                                            $ tanya_drill = 1
                                            $ tanya_karty += 1
                                            jump los_tanya9_speedfight51
                                        else:
                                            if kostka == 4 and tanya_rece == 0:
                                                $ tanya_rece = 1
                                                $ tanya_karty += 1
                                                jump los_tanya9_speedfight51
                                            else:
                                                if kostka == 5 and tanya_stopy == 0:
                                                    $ tanya_stopy = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya9_speedfight51
                                                else:
                                                    if kostka == 6 and tanya_kolano == 0:
                                                        $ tanya_kolano = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya9_speedfight51
                                                    else:
                                                        if kostka == 7 and tanya_brzuch == 0:
                                                            $ tanya_brzuch = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya9_speedfight51
                                                        else:
                                                            if kostka == 8 and tanya_potylice == 0:
                                                                $ tanya_potylice = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya9_speedfight51
                                                            else:
                                                                jump los_tanya9_speedfight51

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_stopy
                            $ tanya_mana -= 1
                            "{i}*Tanya próbowała wykonać atak wymierzony w stopy*{/i}"
                            hide p_stopy
                            jump start_speedfight51

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/stopy.mp3"
                            show p_stopy
                            $ tanya_mana -= 1
                            $ luszcz_hp_now -= 1
                            "{i}*Tanya wykonuje atak wymierzony w stopy*{/i}"
                            hide p_stopy

                            jump start_speedfight51
                        else:
                            play sound "audio/sfx/stopy.mp3"
                            show p_stopy
                            $ tanya_mana -= 1
                            "{i}*Tanya wykonuje atak wymierzony w stopy*{/i}"
                            show screen luszcz_karty_screen
                            label stopy2_speedfight51:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight51
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz13_speedfight51:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz13_speedfight51
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz13_speedfight51
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz13_speedfight51
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz13_speedfight51
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz13_speedfight51
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz13_speedfight51
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz13_speedfight51
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz13_speedfight51
                                                                                else:
                                                                                    jump los_luszcz13_speedfight51

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_stopy
                                            jump start_speedfight51
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight51
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz14_speedfight51:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz14_speedfight51
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz14_speedfight51
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz14_speedfight51
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz14_speedfight51
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz14_speedfight51
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz14_speedfight51
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz14_speedfight51
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz14_speedfight51
                                                                                else:
                                                                                    jump los_luszcz14_speedfight51

                                            $ tanya_shp_now -= 4

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_stopy
                                            jump start_speedfight51

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight51
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz15_speedfight51:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz15_speedfight51
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz15_speedfight51
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz15_speedfight51
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz15_speedfight51
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz15_speedfight51
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz15_speedfight51
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz15_speedfight51
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz15_speedfight51
                                                                                else:
                                                                                    jump los_luszcz15_speedfight51

                                            $ luszcz_hp_now -= 1
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_stopy
                                            jump start_speedfight51
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight51
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz16_speedfight51:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz16_speedfight51
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz16_speedfight51
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz16_speedfight51
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz16_speedfight51
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz16_speedfight51
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz16_speedfight51
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz16_speedfight51
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz16_speedfight51
                                                                                else:
                                                                                    jump los_luszcz16_speedfight51

                                            $ luszcz_hp_now -= 11
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_stopy
                                            jump start_speedfight51

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/stopy.mp3"
                                        $ luszcz_hp_now -= 1
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_stopy

                                        jump start_speedfight51

            if tanya_skala == 1 and tanya_mana >= 4:
                if tanya_mana == 10:
                    $ tanya_karty -= 1
                    label los_tanya2_speedfight51:
                        if tanya_karty == 4:
                            $ tanya_skala = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and tanya_skala == 0:
                                $ tanya_skala = 1
                                $ tanya_karty += 1
                                jump los_tanya2_speedfight51
                            else:
                                if kostka == 2 and tanya_steeeeal == 0:
                                    $ tanya_steeeeal = 1
                                    $ tanya_karty += 1
                                    jump los_tanya2_speedfight51
                                else:
                                    if kostka == 3 and tanya_drill == 0:
                                        $ tanya_drill = 1
                                        $ tanya_karty += 1
                                        jump los_tanya2_speedfight51
                                    else:
                                        if kostka == 4 and tanya_rece == 0:
                                            $ tanya_rece = 1
                                            $ tanya_karty += 1
                                            jump los_tanya2_speedfight51
                                        else:
                                            if kostka == 5 and tanya_stopy == 0:
                                                $ tanya_stopy = 1
                                                $ tanya_karty += 1
                                                jump los_tanya2_speedfight51
                                            else:
                                                if kostka == 6 and tanya_kolano == 0:
                                                    $ tanya_kolano = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya2_speedfight51
                                                else:
                                                    if kostka == 7 and tanya_brzuch == 0:
                                                        $ tanya_brzuch = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya2_speedfight51
                                                    else:
                                                        if kostka == 8 and tanya_potylice == 0:
                                                            $ tanya_potylice = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya2_speedfight51
                                                        else:
                                                            jump los_tanya2_speedfight51
                    $ tanya_tarcza = 3
                    $ tanya_mana -= 4
                    play sound "audio/sfx/shield.mp3"
                    show p_skala
                    "{i}*Tanya użyła umięjetności ”Twardy jak Skała”*{/i}"
                    hide p_skala
                    jump start_speedfight51
                
                else:
                    if tanya_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if tanya_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ tanya_karty -= 1
                        label los_tanya3_speedfight51:
                            if tanya_karty == 4:
                                $ tanya_skala = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and tanya_skala == 0:
                                    $ tanya_skala = 1
                                    $ tanya_karty += 1
                                    jump los_tanya3_speedfight51
                                else:
                                    if kostka == 2 and tanya_steeeeal == 0:
                                        $ tanya_steeeeal = 1
                                        $ tanya_karty += 1
                                        jump los_tanya3_speedfight51
                                    else:
                                        if kostka == 3 and tanya_drill == 0:
                                            $ tanya_drill = 1
                                            $ tanya_karty += 1
                                            jump los_tanya3_speedfight51
                                        else:
                                            if kostka == 4 and tanya_rece == 0:
                                                $ tanya_rece = 1
                                                $ tanya_karty += 1
                                                jump los_tanya3_speedfight51
                                            else:
                                                if kostka == 5 and tanya_stopy == 0:
                                                    $ tanya_stopy = 1
                                                    $ tanya_karty += 1
                                                    jump los_tanya3_speedfight51
                                                else:
                                                    if kostka == 6 and tanya_kolano == 0:
                                                        $ tanya_kolano = 1
                                                        $ tanya_karty += 1
                                                        jump los_tanya3_speedfight51
                                                    else:
                                                        if kostka == 7 and tanya_brzuch == 0:
                                                            $ tanya_brzuch = 1
                                                            $ tanya_karty += 1
                                                            jump los_tanya3_speedfight51
                                                        else:
                                                            if kostka == 8 and tanya_potylice == 0:
                                                                $ tanya_potylice = 1
                                                                $ tanya_karty += 1
                                                                jump los_tanya3_speedfight51
                                                            else:
                                                                jump los_tanya3_speedfight51
                        $ tanya_tarcza = 3
                        $ tanya_mana -= 4
                        play sound "audio/sfx/shield.mp3"
                        show p_skala
                        "{i}*Tanya użyła umięjetności ”Twardy jak Skała”*{/i}"
                        hide p_skala
                        jump start_speedfight51

            jump start_speedfight51