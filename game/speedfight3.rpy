label speedfight31_stats:
    default rem_shp = 35
    default rem_shp_now = rem_shp
    default rem_karty = 0
    default rem_mana = 0
    default rem_zrodelko = 1
    default rem_tarcza = 0

    default rem_skala = 0
    default rem_steeeeal = 0
    default rem_drill = 0
    default rem_rece = 0
    default rem_stopy = 0
    default rem_kolano = 0
    default rem_brzuch = 0
    default rem_potylice = 0
    

label speedfight31:
    label wybor_speedfight31:
        play music "audio/music/rem_fight.mp3"
        scene bg bal14
        show rem fight zorder 10 at wrog3
        show screen rem_speedstats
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

        $ rem_shp_now = rem_shp
        $ rem_mana = 0
        $ rem_zrodelko = 1
        $ rem_karty = 0
        $ rem_tarcza = 0

        $ rem_skala = 0
        $ rem_steeeeal = 0
        $ rem_drill = 0
        $ rem_rece = 0
        $ rem_stopy = 0
        $ rem_kolano = 0
        $ rem_brzuch = 0
        $ rem_potylice = 0

        if przebranie == 1:
            show luszcz fight1 zorder 10 at sojusznik3
        else:
            if przebranie == 2:
                show luszcz fight2 zorder 10 at sojusznik3
            else:
                show luszcz fight3 zorder 10 at sojusznik3

        burmistrz "Zaczynajmny!"

        label los_luszcz_speedfight31:
            if luszcz_karty == 4:
                jump los_rem_speedfight31
            else:
                $ kostka = renpy.random.randint(1, 8)
                if kostka == 1 and luszcz_skala == 0:
                    $ luszcz_skala = 1
                    $ luszcz_karty += 1
                    jump los_luszcz_speedfight31
                else:
                    if kostka == 2 and luszcz_steeeeal == 0:
                        $ luszcz_steeeeal = 1
                        $ luszcz_karty += 1
                        jump los_luszcz_speedfight31
                    else:
                        if kostka == 3 and luszcz_drill == 0:
                            $ luszcz_drill = 1
                            $ luszcz_karty += 1
                            jump los_luszcz_speedfight31
                        else:
                            if kostka == 4 and luszcz_rece == 0:
                                $ luszcz_rece = 1
                                $ luszcz_karty += 1
                                jump los_luszcz_speedfight31
                            else:
                                if kostka == 5 and luszcz_stopy == 0:
                                    $ luszcz_stopy = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz_speedfight31
                                else:
                                    if kostka == 6 and luszcz_kolano == 0:
                                        $ luszcz_kolano = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz_speedfight31
                                    else:
                                        if kostka == 7 and luszcz_brzuch == 0:
                                            $ luszcz_brzuch = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz_speedfight31
                                        else:
                                            if kostka == 8 and luszcz_potylice == 0:
                                                $ luszcz_potylice = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz_speedfight31
                                            else:
                                                jump los_luszcz_speedfight31

        label los_rem_speedfight31:
            if rem_karty == 4:
                jump start_speedfight31
            else:
                $ kostka = renpy.random.randint(1, 8)
                if kostka == 1 and rem_skala == 0:
                    $ rem_skala = 1
                    $ rem_karty += 1
                    jump los_rem_speedfight31
                else:
                    if kostka == 2 and rem_steeeeal == 0:
                        $ rem_steeeeal = 1
                        $ rem_karty += 1
                        jump los_rem_speedfight31
                    else:
                        if kostka == 3 and rem_drill == 0:
                            $ rem_drill = 1
                            $ rem_karty += 1
                            jump los_rem_speedfight31
                        else:
                            if kostka == 4 and rem_rece == 0:
                                $ rem_rece = 1
                                $ rem_karty += 1
                                jump los_rem_speedfight31
                            else:
                                if kostka == 5 and rem_stopy == 0:
                                    $ rem_stopy = 1
                                    $ rem_karty += 1
                                    jump los_rem_speedfight31
                                else:
                                    if kostka == 6 and rem_kolano == 0:
                                        $ rem_kolano = 1
                                        $ rem_karty += 1
                                        jump los_rem_speedfight31
                                    else:
                                        if kostka == 7 and rem_brzuch == 0:
                                            $ rem_brzuch = 1
                                            $ rem_karty += 1
                                            jump los_rem_speedfight31
                                        else:
                                            if kostka == 8 and rem_potylice == 0:
                                                $ rem_potylice = 1
                                                $ rem_karty += 1
                                                jump los_rem_speedfight31
                                            else:
                                                jump los_rem_speedfight31


        
    label start_speedfight31:
        show screen luszcz_karty_screen

        if luszcz_hp_now <= 0:
            hide screen rem_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump przegranko_speedfight31
        
        if rem_shp_now <= 0:
            hide screen rem_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump wygranko_speedfight31
        
        if luszcz_mana + luszcz_zrodelko > 10:
            $ luszcz_mana = 10
        else:
            $ luszcz_mana += luszcz_zrodelko

        if rem_mana + rem_zrodelko > 10:
            $ rem_mana = 10
        else:
            $ rem_mana += rem_zrodelko

        if luszcz_tarcza > 0:
            $ luszcz_tarcza -= 1

        label ruch1_speedfight31:
            menu:
                "{b}Twardy jak Skała (4){/b}" if luszcz_skala == 1:
                    if luszcz_mana < 4:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight31
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz1_speedfight31:
                            if luszcz_karty == 4:
                                $ luszcz_skala = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz1_speedfight31
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz1_speedfight31
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz1_speedfight31
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz1_speedfight31
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz1_speedfight31
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz1_speedfight31
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz1_speedfight31
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz1_speedfight31
                                                            else:
                                                                jump los_luszcz1_speedfight31
                        
                        $ luszcz_tarcza = 3
                        $ luszcz_mana -= 4
                        play sound "audio/sfx/shield.mp3"
                        show l_skala
                        hide screen luszcz_karty_screen
                        "{i}Łuszcz użył umięjetności ”Twardy jak Skała”{/i}"
                        hide l_skala
                        jump end_speedfight31

                "{b}Ręce, które leczą (8){/b}" if luszcz_rece == 1:
                    if luszcz_mana < 8:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight31
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz2_speedfight31:
                            if luszcz_karty == 4:
                                $ luszcz_rece = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz2_speedfight31
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz2_speedfight31
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz2_speedfight31
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz2_speedfight31
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz2_speedfight31
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz2_speedfight31
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz2_speedfight31
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz2_speedfight31
                                                            else:
                                                                jump los_luszcz2_speedfight31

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
                        jump end_speedfight31

                "{b}Steeeeal (3){/b}" if luszcz_steeeeal == 1:
                    if luszcz_mana < 3:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight31
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz3_speedfight31:
                            if luszcz_karty == 4:
                                $ luszcz_steeeeal = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz3_speedfight31
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz3_speedfight31
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz3_speedfight31
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz3_speedfight31
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz3_speedfight31
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz3_speedfight31
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz3_speedfight31
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz3_speedfight31
                                                            else:
                                                                jump los_luszcz3_speedfight31

                        if luszcz_mana + rem_mana // 2 <= 10:
                            $ luszcz_mana = luszcz_mana + rem_mana // 2
                        else:
                            $ luszcz_mana = 10
                        
                        $ rem_mana = rem_mana // 2
                        $ luszcz_mana -= 3
                        play sound "audio/sfx/steal.mp3"
                        show l_steeeeal
                        hide screen luszcz_karty_screen
                        "{i}Łuszcz użył umięjetności ”Steeeeal”{/i}"
                        hide l_steeeeal
                        jump end_speedfight31

                "{b}Drill, baby, drill (10){/b}" if luszcz_drill == 1:
                    if luszcz_mana < 10:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight31
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz4_speedfight31:
                            if luszcz_karty == 4:
                                $ luszcz_drill = 2
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz4_speedfight31
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz4_speedfight31
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz4_speedfight31
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz4_speedfight31
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz4_speedfight31
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz4_speedfight31
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz4_speedfight31
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz4_speedfight31
                                                            else:
                                                                jump los_luszcz4_speedfight31

                        $ luszcz_zrodelko += 1
                        $ luszcz_mana -= 10
                        play sound "audio/sfx/drill.mp3"
                        show l_drill
                        hide screen luszcz_karty_screen
                        "{i}Łuszcz użył umięjetności ”Drill, baby, drill”{/i}"
                        hide l_drill
                        jump end_speedfight31

                "{b}Atak wymierzony w stopy (1){/b}" if luszcz_stopy == 1:
                    if luszcz_mana < 1:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight31
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz5_speedfight31:
                            if luszcz_karty == 4:
                                $ luszcz_stopy = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz5_speedfight31
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz5_speedfight31
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz5_speedfight31
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz5_speedfight31
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz5_speedfight31
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz5_speedfight31
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz5_speedfight31
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz5_speedfight31
                                                            else:
                                                                jump los_luszcz5_speedfight31

                        if rem_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_stopy
                            $ luszcz_mana -= 1
                            "{i}*Łuszcz próbował wykonać atak wymierzony w stopy*{/i}"
                            hide l_stopy
                            jump end_speedfight31

                        if rem_kolano == 1 and rem_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ luszcz_hp_now -= 4

                                $ rem_karty -= 1
                                label los_rem10_speedfight31:
                                    if rem_karty == 4:
                                        $ rem_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and rem_skala == 0:
                                            $ rem_skala = 1
                                            $ rem_karty += 1
                                            jump los_rem10_speedfight31
                                        else:
                                            if kostka == 2 and rem_steeeeal == 0:
                                                $ rem_steeeeal = 1
                                                $ rem_karty += 1
                                                jump los_rem10_speedfight31
                                            else:
                                                if kostka == 3 and rem_drill == 0:
                                                    $ rem_drill = 1
                                                    $ rem_karty += 1
                                                    jump los_rem10_speedfight31
                                                else:
                                                    if kostka == 4 and rem_rece == 0:
                                                        $ rem_rece = 1
                                                        $ rem_karty += 1
                                                        jump los_rem10_speedfight31
                                                    else:
                                                        if kostka == 5 and rem_stopy == 0:
                                                            $ rem_stopy = 1
                                                            $ rem_karty += 1
                                                            jump los_rem10_speedfight31
                                                        else:
                                                            if kostka == 6 and rem_kolano == 0:
                                                                $ rem_kolano = 1
                                                                $ rem_karty += 1
                                                                jump los_rem10_speedfight31
                                                            else:
                                                                if kostka == 7 and rem_brzuch == 0:
                                                                    $ rem_brzuch = 1
                                                                    $ rem_karty += 1
                                                                    jump los_rem10_speedfight31
                                                                else:
                                                                    if kostka == 8 and rem_potylice == 0:
                                                                        $ rem_potylice = 1
                                                                        $ rem_karty += 1
                                                                        jump los_rem10_speedfight31
                                                                    else:
                                                                        jump los_rem10_speedfight31

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ rem_mana -= 3
                                "{i}*Rem kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_stopy
                                hide p_kolano
                                jump end_speedfight31

                        if rem_stopy == 1 and rem_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ rem_karty -= 1
                                label los_rem11_speedfight31:
                                    if rem_karty == 4:
                                        $ rem_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and rem_skala == 0:
                                            $ rem_skala = 1
                                            $ rem_karty += 1
                                            jump los_rem11_speedfight31
                                        else:
                                            if kostka == 2 and rem_steeeeal == 0:
                                                $ rem_steeeeal = 1
                                                $ rem_karty += 1
                                                jump los_rem11_speedfight31
                                            else:
                                                if kostka == 3 and rem_drill == 0:
                                                    $ rem_drill = 1
                                                    $ rem_karty += 1
                                                    jump los_rem11_speedfight31
                                                else:
                                                    if kostka == 4 and rem_rece == 0:
                                                        $ rem_rece = 1
                                                        $ rem_karty += 1
                                                        jump los_rem11_speedfight31
                                                    else:
                                                        if kostka == 5 and rem_stopy == 0:
                                                            $ rem_stopy = 1
                                                            $ rem_karty += 1
                                                            jump los_rem11_speedfight31
                                                        else:
                                                            if kostka == 6 and rem_kolano == 0:
                                                                $ rem_kolano = 1
                                                                $ rem_karty += 1
                                                                jump los_rem11_speedfight31
                                                            else:
                                                                if kostka == 7 and rem_brzuch == 0:
                                                                    $ rem_brzuch = 1
                                                                    $ rem_karty += 1
                                                                    jump los_rem11_speedfight31
                                                                else:
                                                                    if kostka == 8 and rem_potylice == 0:
                                                                        $ rem_potylice = 1
                                                                        $ rem_karty += 1
                                                                        jump los_rem11_speedfight31
                                                                    else:
                                                                        jump los_rem11_speedfight31

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ rem_mana -= 1
                                "{i}*Rem kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_stopy
                                hide p_stopy
                                jump end_speedfight31
                        
                        if rem_brzuch == 1 and rem_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ rem_shp_now -= 1
                                $ rem_karty -= 1
                                label los_rem12_speedfight31:
                                    if rem_karty == 4:
                                        $ rem_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and rem_skala == 0:
                                            $ rem_skala = 1
                                            $ rem_karty += 1
                                            jump los_rem12_speedfight31
                                        else:
                                            if kostka == 2 and rem_steeeeal == 0:
                                                $ rem_steeeeal = 1
                                                $ rem_karty += 1
                                                jump los_rem12_speedfight31
                                            else:
                                                if kostka == 3 and rem_drill == 0:
                                                    $ rem_drill = 1
                                                    $ rem_karty += 1
                                                    jump los_rem12_speedfight31
                                                else:
                                                    if kostka == 4 and rem_rece == 0:
                                                        $ rem_rece = 1
                                                        $ rem_karty += 1
                                                        jump los_rem12_speedfight31
                                                    else:
                                                        if kostka == 5 and rem_stopy == 0:
                                                            $ rem_stopy = 1
                                                            $ rem_karty += 1
                                                            jump los_rem12_speedfight31
                                                        else:
                                                            if kostka == 6 and rem_kolano == 0:
                                                                $ rem_kolano = 1
                                                                $ rem_karty += 1
                                                                jump los_rem12_speedfight31
                                                            else:
                                                                if kostka == 7 and rem_brzuch == 0:
                                                                    $ rem_brzuch = 1
                                                                    $ rem_karty += 1
                                                                    jump los_rem12_speedfight31
                                                                else:
                                                                    if kostka == 8 and rem_potylice == 0:
                                                                        $ rem_potylice = 1
                                                                        $ rem_karty += 1
                                                                        jump los_rem12_speedfight31
                                                                    else:
                                                                        jump los_rem12_speedfight31

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ rem_mana -= 5
                                "{i}*Rem kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_stopy
                                hide p_brzuch
                                jump end_speedfight31
                        
                        if rem_potylice == 1 and rem_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ rem_shp_now -= 11
                                $ rem_karty -= 1
                                label los_rem13_speedfight31:
                                    if rem_karty == 4:
                                        $ rem_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and rem_skala == 0:
                                            $ rem_skala = 1
                                            $ rem_karty += 1
                                            jump los_rem13_speedfight31
                                        else:
                                            if kostka == 2 and rem_steeeeal == 0:
                                                $ rem_steeeeal = 1
                                                $ rem_karty += 1
                                                jump los_rem13_speedfight31
                                            else:
                                                if kostka == 3 and rem_drill == 0:
                                                    $ rem_drill = 1
                                                    $ rem_karty += 1
                                                    jump los_rem13_speedfight31
                                                else:
                                                    if kostka == 4 and rem_rece == 0:
                                                        $ rem_rece = 1
                                                        $ rem_karty += 1
                                                        jump los_rem13_speedfight31
                                                    else:
                                                        if kostka == 5 and rem_stopy == 0:
                                                            $ rem_stopy = 1
                                                            $ rem_karty += 1
                                                            jump los_rem13_speedfight31
                                                        else:
                                                            if kostka == 6 and rem_kolano == 0:
                                                                $ rem_kolano = 1
                                                                $ rem_karty += 1
                                                                jump los_rem13_speedfight31
                                                            else:
                                                                if kostka == 7 and rem_brzuch == 0:
                                                                    $ rem_brzuch = 1
                                                                    $ rem_karty += 1
                                                                    jump los_rem13_speedfight31
                                                                else:
                                                                    if kostka == 8 and rem_potylice == 0:
                                                                        $ rem_potylice = 1
                                                                        $ rem_karty += 1
                                                                        jump los_rem13_speedfight31
                                                                    else:
                                                                        jump los_rem13_speedfight31

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ rem_mana -= 7
                                "{i}*Rem kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_stopy
                                hide p_potylice
                                jump end_speedfight31
                        
                        play sound "audio/sfx/stopy.mp3"
                        hide screen luszcz_karty_screen
                        show l_stopy
                        $ luszcz_mana -= 1
                        $ rem_shp_now -= 1
                        "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"
                        hide l_stopy
                        jump end_speedfight31

                "{b}Atak wymierzony w kolano (3){/b}" if luszcz_kolano == 1:
                    if luszcz_mana < 3:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight31
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz6_speedfight31:
                            if luszcz_karty == 4:
                                $ luszcz_kolano = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz6_speedfight31
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz6_speedfight31
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz6_speedfight31
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz6_speedfight31
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz6_speedfight31
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz6_speedfight31
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz6_speedfight31
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz6_speedfight31
                                                            else:
                                                                jump los_luszcz6_speedfight31

                        if rem_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_kolano
                            $ luszcz_mana -= 3
                            "{i}*Łuszcz próbował wykonać atak wymierzony w kolano*{/i}"
                            hide l_kolano
                            jump end_speedfight31

                        if rem_brzuch == 1 and rem_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ luszcz_hp_now -= 7
                                $ rem_karty -= 1
                                label los_rem14_speedfight31:
                                    if rem_karty == 4:
                                        $ rem_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and rem_skala == 0:
                                            $ rem_skala = 1
                                            $ rem_karty += 1
                                            jump los_rem14_speedfight31
                                        else:
                                            if kostka == 2 and rem_steeeeal == 0:
                                                $ rem_steeeeal = 1
                                                $ rem_karty += 1
                                                jump los_rem14_speedfight31
                                            else:
                                                if kostka == 3 and rem_drill == 0:
                                                    $ rem_drill = 1
                                                    $ rem_karty += 1
                                                    jump los_rem14_speedfight31
                                                else:
                                                    if kostka == 4 and rem_rece == 0:
                                                        $ rem_rece = 1
                                                        $ rem_karty += 1
                                                        jump los_rem14_speedfight31
                                                    else:
                                                        if kostka == 5 and rem_stopy == 0:
                                                            $ rem_stopy = 1
                                                            $ rem_karty += 1
                                                            jump los_rem14_speedfight31
                                                        else:
                                                            if kostka == 6 and rem_kolano == 0:
                                                                $ rem_kolano = 1
                                                                $ rem_karty += 1
                                                                jump los_rem14_speedfight31
                                                            else:
                                                                if kostka == 7 and rem_brzuch == 0:
                                                                    $ rem_brzuch = 1
                                                                    $ rem_karty += 1
                                                                    jump los_rem14_speedfight31
                                                                else:
                                                                    if kostka == 8 and rem_potylice == 0:
                                                                        $ rem_potylice = 1
                                                                        $ rem_karty += 1
                                                                        jump los_rem14_speedfight31
                                                                    else:
                                                                        jump los_rem14_speedfight31

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ rem_mana -= 5
                                "{i}*Rem kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_kolano
                                hide p_brzuch
                                jump end_speedfight31
                        
                        if rem_kolano == 1 and rem_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ rem_karty -= 1
                                label los_rem15_speedfight31:
                                    if rem_karty == 4:
                                        $ rem_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and rem_skala == 0:
                                            $ rem_skala = 1
                                            $ rem_karty += 1
                                            jump los_rem15_speedfight31
                                        else:
                                            if kostka == 2 and rem_steeeeal == 0:
                                                $ rem_steeeeal = 1
                                                $ rem_karty += 1
                                                jump los_rem15_speedfight31
                                            else:
                                                if kostka == 3 and rem_drill == 0:
                                                    $ rem_drill = 1
                                                    $ rem_karty += 1
                                                    jump los_rem15_speedfight31
                                                else:
                                                    if kostka == 4 and rem_rece == 0:
                                                        $ rem_rece = 1
                                                        $ rem_karty += 1
                                                        jump los_rem15_speedfight31
                                                    else:
                                                        if kostka == 5 and rem_stopy == 0:
                                                            $ rem_stopy = 1
                                                            $ rem_karty += 1
                                                            jump los_rem15_speedfight31
                                                        else:
                                                            if kostka == 6 and rem_kolano == 0:
                                                                $ rem_kolano = 1
                                                                $ rem_karty += 1
                                                                jump los_rem15_speedfight31
                                                            else:
                                                                if kostka == 7 and rem_brzuch == 0:
                                                                    $ rem_brzuch = 1
                                                                    $ rem_karty += 1
                                                                    jump los_rem15_speedfight31
                                                                else:
                                                                    if kostka == 8 and rem_potylice == 0:
                                                                        $ rem_potylice = 1
                                                                        $ rem_karty += 1
                                                                        jump los_rem15_speedfight31
                                                                    else:
                                                                        jump los_rem15_speedfight31

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ rem_mana -= 3
                                "{i}*Rem kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_kolano
                                hide p_kolano
                                jump end_speedfight31
                        
                        if rem_potylice == 1 and rem_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ rem_shp_now -= 4
                                $ rem_karty -= 1
                                label los_rem16_speedfight31:
                                    if rem_karty == 4:
                                        $ rem_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and rem_skala == 0:
                                            $ rem_skala = 1
                                            $ rem_karty += 1
                                            jump los_rem16_speedfight31
                                        else:
                                            if kostka == 2 and rem_steeeeal == 0:
                                                $ rem_steeeeal = 1
                                                $ rem_karty += 1
                                                jump los_rem16_speedfight31
                                            else:
                                                if kostka == 3 and rem_drill == 0:
                                                    $ rem_drill = 1
                                                    $ rem_karty += 1
                                                    jump los_rem16_speedfight31
                                                else:
                                                    if kostka == 4 and rem_rece == 0:
                                                        $ rem_rece = 1
                                                        $ rem_karty += 1
                                                        jump los_rem16_speedfight31
                                                    else:
                                                        if kostka == 5 and rem_stopy == 0:
                                                            $ rem_stopy = 1
                                                            $ rem_karty += 1
                                                            jump los_rem16_speedfight31
                                                        else:
                                                            if kostka == 6 and rem_kolano == 0:
                                                                $ rem_kolano = 1
                                                                $ rem_karty += 1
                                                                jump los_rem16_speedfight31
                                                            else:
                                                                if kostka == 7 and rem_brzuch == 0:
                                                                    $ rem_brzuch = 1
                                                                    $ rem_karty += 1
                                                                    jump los_rem16_speedfight31
                                                                else:
                                                                    if kostka == 8 and rem_potylice == 0:
                                                                        $ rem_potylice = 1
                                                                        $ rem_karty += 1
                                                                        jump los_rem16_speedfight31
                                                                    else:
                                                                        jump los_rem16_speedfight31

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ rem_mana -= 7
                                "{i}*Rem kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_kolano
                                hide p_potylice
                                jump end_speedfight31
                        
                        if rem_stopy == 1 and rem_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ rem_shp_now -= 5
                                $ rem_karty -= 1
                                label los_rem17_speedfight31:
                                    if rem_karty == 4:
                                        $ rem_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and rem_skala == 0:
                                            $ rem_skala = 1
                                            $ rem_karty += 1
                                            jump los_rem17_speedfight31
                                        else:
                                            if kostka == 2 and rem_steeeeal == 0:
                                                $ rem_steeeeal = 1
                                                $ rem_karty += 1
                                                jump los_rem17_speedfight31
                                            else:
                                                if kostka == 3 and rem_drill == 0:
                                                    $ rem_drill = 1
                                                    $ rem_karty += 1
                                                    jump los_rem17_speedfight31
                                                else:
                                                    if kostka == 4 and rem_rece == 0:
                                                        $ rem_rece = 1
                                                        $ rem_karty += 1
                                                        jump los_rem17_speedfight31
                                                    else:
                                                        if kostka == 5 and rem_stopy == 0:
                                                            $ rem_stopy = 1
                                                            $ rem_karty += 1
                                                            jump los_rem17_speedfight31
                                                        else:
                                                            if kostka == 6 and rem_kolano == 0:
                                                                $ rem_kolano = 1
                                                                $ rem_karty += 1
                                                                jump los_rem17_speedfight31
                                                            else:
                                                                if kostka == 7 and rem_brzuch == 0:
                                                                    $ rem_brzuch = 1
                                                                    $ rem_karty += 1
                                                                    jump los_rem17_speedfight31
                                                                else:
                                                                    if kostka == 8 and rem_potylice == 0:
                                                                        $ rem_potylice = 1
                                                                        $ rem_karty += 1
                                                                        jump los_rem17_speedfight31
                                                                    else:
                                                                        jump los_rem17_speedfight31

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ rem_mana -= 1
                                "{i}*Rem kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_kolano
                                hide p_stopy
                                jump end_speedfight31
                        
                        play sound "audio/sfx/kolano.mp3"
                        hide screen luszcz_karty_screen
                        show l_kolano
                        $ luszcz_mana -= 3
                        $ rem_shp_now -= 4
                        "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"
                        hide l_kolano
                        jump end_speedfight31

                "{b}Atak wymierzony w brzuch (5){/b}" if luszcz_brzuch == 1:
                    if luszcz_mana < 5:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight31
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz7_speedfight31:
                            if luszcz_karty == 4:
                                $ luszcz_brzuch = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz7_speedfight31
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz7_speedfight31
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz7_speedfight31
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz7_speedfight31
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz7_speedfight31
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz7_speedfight31
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz7_speedfight31
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz7_speedfight31
                                                            else:
                                                                jump los_luszcz7_speedfight31

                        if rem_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_brzuch
                            $ luszcz_mana -= 5
                            "{i}*Łuszcz próbował wykonać atak wymierzony w brzuch*{/i}"
                            hide l_brzuch
                            jump end_speedfight31

                        if rem_potylice == 1 and rem_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ luszcz_hp_now -= 10
                                $ rem_karty -= 1
                                label los_rem18_speedfight31:
                                    if rem_karty == 4:
                                        $ rem_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and rem_skala == 0:
                                            $ rem_skala = 1
                                            $ rem_karty += 1
                                            jump los_rem18_speedfight31
                                        else:
                                            if kostka == 2 and rem_steeeeal == 0:
                                                $ rem_steeeeal = 1
                                                $ rem_karty += 1
                                                jump los_rem18_speedfight31
                                            else:
                                                if kostka == 3 and rem_drill == 0:
                                                    $ rem_drill = 1
                                                    $ rem_karty += 1
                                                    jump los_rem18_speedfight31
                                                else:
                                                    if kostka == 4 and rem_rece == 0:
                                                        $ rem_rece = 1
                                                        $ rem_karty += 1
                                                        jump los_rem18_speedfight31
                                                    else:
                                                        if kostka == 5 and rem_stopy == 0:
                                                            $ rem_stopy = 1
                                                            $ rem_karty += 1
                                                            jump los_rem18_speedfight31
                                                        else:
                                                            if kostka == 6 and rem_kolano == 0:
                                                                $ rem_kolano = 1
                                                                $ rem_karty += 1
                                                                jump los_rem18_speedfight31
                                                            else:
                                                                if kostka == 7 and rem_brzuch == 0:
                                                                    $ rem_brzuch = 1
                                                                    $ rem_karty += 1
                                                                    jump los_rem18_speedfight31
                                                                else:
                                                                    if kostka == 8 and rem_potylice == 0:
                                                                        $ rem_potylice = 1
                                                                        $ rem_karty += 1
                                                                        jump los_rem18_speedfight31
                                                                    else:
                                                                        jump los_rem18_speedfight31

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ rem_mana -= 7
                                "{i}*Rem kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_brzuch
                                hide p_potylice
                                jump end_speedfight31

                        if rem_brzuch == 1 and rem_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ rem_karty -= 1
                                label los_rem19_speedfight31:
                                    if rem_karty == 4:
                                        $ rem_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and rem_skala == 0:
                                            $ rem_skala = 1
                                            $ rem_karty += 1
                                            jump los_rem19_speedfight31
                                        else:
                                            if kostka == 2 and rem_steeeeal == 0:
                                                $ rem_steeeeal = 1
                                                $ rem_karty += 1
                                                jump los_rem19_speedfight31
                                            else:
                                                if kostka == 3 and rem_drill == 0:
                                                    $ rem_drill = 1
                                                    $ rem_karty += 1
                                                    jump los_rem19_speedfight31
                                                else:
                                                    if kostka == 4 and rem_rece == 0:
                                                        $ rem_rece = 1
                                                        $ rem_karty += 1
                                                        jump los_rem19_speedfight31
                                                    else:
                                                        if kostka == 5 and rem_stopy == 0:
                                                            $ rem_stopy = 1
                                                            $ rem_karty += 1
                                                            jump los_rem19_speedfight31
                                                        else:
                                                            if kostka == 6 and rem_kolano == 0:
                                                                $ rem_kolano = 1
                                                                $ rem_karty += 1
                                                                jump los_rem19_speedfight31
                                                            else:
                                                                if kostka == 7 and rem_brzuch == 0:
                                                                    $ rem_brzuch = 1
                                                                    $ rem_karty += 1
                                                                    jump los_rem19_speedfight31
                                                                else:
                                                                    if kostka == 8 and rem_potylice == 0:
                                                                        $ rem_potylice = 1
                                                                        $ rem_karty += 1
                                                                        jump los_rem19_speedfight31
                                                                    else:
                                                                        jump los_rem19_speedfight31

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ rem_mana -= 5
                                "{i}*Rem kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_brzuch
                                hide p_brzuch
                                jump end_speedfight31
                        
                        if rem_stopy == 1 and rem_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ rem_shp_now -= 7
                                $ rem_karty -= 1
                                label los_rem20_speedfight31:
                                    if rem_karty == 4:
                                        $ rem_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and rem_skala == 0:
                                            $ rem_skala = 1
                                            $ rem_karty += 1
                                            jump los_rem20_speedfight31
                                        else:
                                            if kostka == 2 and rem_steeeeal == 0:
                                                $ rem_steeeeal = 1
                                                $ rem_karty += 1
                                                jump los_rem20_speedfight31
                                            else:
                                                if kostka == 3 and rem_drill == 0:
                                                    $ rem_drill = 1
                                                    $ rem_karty += 1
                                                    jump los_rem20_speedfight31
                                                else:
                                                    if kostka == 4 and rem_rece == 0:
                                                        $ rem_rece = 1
                                                        $ rem_karty += 1
                                                        jump los_rem20_speedfight31
                                                    else:
                                                        if kostka == 5 and rem_stopy == 0:
                                                            $ rem_stopy = 1
                                                            $ rem_karty += 1
                                                            jump los_rem20_speedfight31
                                                        else:
                                                            if kostka == 6 and rem_kolano == 0:
                                                                $ rem_kolano = 1
                                                                $ rem_karty += 1
                                                                jump los_rem20_speedfight31
                                                            else:
                                                                if kostka == 7 and rem_brzuch == 0:
                                                                    $ rem_brzuch = 1
                                                                    $ rem_karty += 1
                                                                    jump los_rem20_speedfight31
                                                                else:
                                                                    if kostka == 8 and rem_potylice == 0:
                                                                        $ rem_potylice = 1
                                                                        $ rem_karty += 1
                                                                        jump los_rem20_speedfight31
                                                                    else:
                                                                        jump los_rem20_speedfight31

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ rem_mana -= 1
                                "{i}*Rem kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_brzuch
                                hide p_stopy
                                jump end_speedfight31
                        
                        if rem_kolano == 1 and rem_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ rem_shp_now -= 11
                                $ rem_karty -= 1
                                label los_rem21_speedfight31:
                                    if rem_karty == 4:
                                        $ rem_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and rem_skala == 0:
                                            $ rem_skala = 1
                                            $ rem_karty += 1
                                            jump los_rem21_speedfight31
                                        else:
                                            if kostka == 2 and rem_steeeeal == 0:
                                                $ rem_steeeeal = 1
                                                $ rem_karty += 1
                                                jump los_rem21_speedfight31
                                            else:
                                                if kostka == 3 and rem_drill == 0:
                                                    $ rem_drill = 1
                                                    $ rem_karty += 1
                                                    jump los_rem21_speedfight31
                                                else:
                                                    if kostka == 4 and rem_rece == 0:
                                                        $ rem_rece = 1
                                                        $ rem_karty += 1
                                                        jump los_rem21_speedfight31
                                                    else:
                                                        if kostka == 5 and rem_stopy == 0:
                                                            $ rem_stopy = 1
                                                            $ rem_karty += 1
                                                            jump los_rem21_speedfight31
                                                        else:
                                                            if kostka == 6 and rem_kolano == 0:
                                                                $ rem_kolano = 1
                                                                $ rem_karty += 1
                                                                jump los_rem21_speedfight31
                                                            else:
                                                                if kostka == 7 and rem_brzuch == 0:
                                                                    $ rem_brzuch = 1
                                                                    $ rem_karty += 1
                                                                    jump los_rem21_speedfight31
                                                                else:
                                                                    if kostka == 8 and rem_potylice == 0:
                                                                        $ rem_potylice = 1
                                                                        $ rem_karty += 1
                                                                        jump los_rem21_speedfight31
                                                                    else:
                                                                        jump los_rem21_speedfight31

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ rem_mana -= 3
                                "{i}*Rem kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_brzuch
                                hide p_kolano
                                jump end_speedfight31
                        
                        play sound "audio/sfx/brzuch.mp3"
                        hide screen luszcz_karty_screen
                        show l_brzuch
                        $ luszcz_mana -= 5
                        $ rem_shp_now -= 7
                        "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"
                        hide l_brzuch
                        jump end_speedfight31

                "{b}Atak wymierzony w potylicę (7){/b}" if luszcz_potylice == 1:
                    if luszcz_mana < 7:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight31
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz8_speedfight31:
                            if luszcz_karty == 4:
                                $ luszcz_potylice = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz8_speedfight31
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz8_speedfight31
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz8_speedfight31
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz8_speedfight31
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz8_speedfight31
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz8_speedfight31
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz8_speedfight31
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz8_speedfight31
                                                            else:
                                                                jump los_luszcz8_speedfight31
                        
                        if rem_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_potylice
                            $ luszcz_mana -= 7
                            "{i}*Łuszcz próbował wykonać atak wymierzony w potylicę*{/i}"
                            hide l_potylice
                            jump end_speedfight31

                        if rem_stopy == 1 and rem_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ luszcz_hp_now -= 1
                                $ rem_karty -= 1
                                label los_rem22_speedfight31:
                                    if rem_karty == 4:
                                        $ rem_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and rem_skala == 0:
                                            $ rem_skala = 1
                                            $ rem_karty += 1
                                            jump los_rem22_speedfight31
                                        else:
                                            if kostka == 2 and rem_steeeeal == 0:
                                                $ rem_steeeeal = 1
                                                $ rem_karty += 1
                                                jump los_rem22_speedfight31
                                            else:
                                                if kostka == 3 and rem_drill == 0:
                                                    $ rem_drill = 1
                                                    $ rem_karty += 1
                                                    jump los_rem22_speedfight31
                                                else:
                                                    if kostka == 4 and rem_rece == 0:
                                                        $ rem_rece = 1
                                                        $ rem_karty += 1
                                                        jump los_rem22_speedfight31
                                                    else:
                                                        if kostka == 5 and rem_stopy == 0:
                                                            $ rem_stopy = 1
                                                            $ rem_karty += 1
                                                            jump los_rem22_speedfight31
                                                        else:
                                                            if kostka == 6 and rem_kolano == 0:
                                                                $ rem_kolano = 1
                                                                $ rem_karty += 1
                                                                jump los_rem22_speedfight31
                                                            else:
                                                                if kostka == 7 and rem_brzuch == 0:
                                                                    $ rem_brzuch = 1
                                                                    $ rem_karty += 1
                                                                    jump los_rem22_speedfight31
                                                                else:
                                                                    if kostka == 8 and rem_potylice == 0:
                                                                        $ rem_potylice = 1
                                                                        $ rem_karty += 1
                                                                        jump los_rem22_speedfight31
                                                                    else:
                                                                        jump los_rem22_speedfight31

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ rem_mana -= 1
                                "{i}*Rem kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_potylice
                                hide p_stopy
                                jump end_speedfight31
                        
                        if rem_potylice == 1 and rem_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ rem_karty -= 1
                                label los_rem23_speedfight31:
                                    if rem_karty == 4:
                                        $ rem_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and rem_skala == 0:
                                            $ rem_skala = 1
                                            $ rem_karty += 1
                                            jump los_rem23_speedfight31
                                        else:
                                            if kostka == 2 and rem_steeeeal == 0:
                                                $ rem_steeeeal = 1
                                                $ rem_karty += 1
                                                jump los_rem23_speedfight31
                                            else:
                                                if kostka == 3 and rem_drill == 0:
                                                    $ rem_drill = 1
                                                    $ rem_karty += 1
                                                    jump los_rem23_speedfight31
                                                else:
                                                    if kostka == 4 and rem_rece == 0:
                                                        $ rem_rece = 1
                                                        $ rem_karty += 1
                                                        jump los_rem23_speedfight31
                                                    else:
                                                        if kostka == 5 and rem_stopy == 0:
                                                            $ rem_stopy = 1
                                                            $ rem_karty += 1
                                                            jump los_rem23_speedfight31
                                                        else:
                                                            if kostka == 6 and rem_kolano == 0:
                                                                $ rem_kolano = 1
                                                                $ rem_karty += 1
                                                                jump los_rem23_speedfight31
                                                            else:
                                                                if kostka == 7 and rem_brzuch == 0:
                                                                    $ rem_brzuch = 1
                                                                    $ rem_karty += 1
                                                                    jump los_rem23_speedfight31
                                                                else:
                                                                    if kostka == 8 and rem_potylice == 0:
                                                                        $ rem_potylice = 1
                                                                        $ rem_karty += 1
                                                                        jump los_rem23_speedfight31
                                                                    else:
                                                                        jump los_rem23_speedfight31

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ rem_mana -= 1
                                "{i}*Rem kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_potylice
                                hide p_potylice
                                jump end_speedfight31
                        
                        if rem_kolano == 1 and rem_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ rem_shp_now -= 10
                                $ rem_karty -= 1
                                label los_rem24_speedfight31:
                                    if rem_karty == 4:
                                        $ rem_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and rem_skala == 0:
                                            $ rem_skala = 1
                                            $ rem_karty += 1
                                            jump los_rem24_speedfight31
                                        else:
                                            if kostka == 2 and rem_steeeeal == 0:
                                                $ rem_steeeeal = 1
                                                $ rem_karty += 1
                                                jump los_rem24_speedfight31
                                            else:
                                                if kostka == 3 and rem_drill == 0:
                                                    $ rem_drill = 1
                                                    $ rem_karty += 1
                                                    jump los_rem24_speedfight31
                                                else:
                                                    if kostka == 4 and rem_rece == 0:
                                                        $ rem_rece = 1
                                                        $ rem_karty += 1
                                                        jump los_rem24_speedfight31
                                                    else:
                                                        if kostka == 5 and rem_stopy == 0:
                                                            $ rem_stopy = 1
                                                            $ rem_karty += 1
                                                            jump los_rem24_speedfight31
                                                        else:
                                                            if kostka == 6 and rem_kolano == 0:
                                                                $ rem_kolano = 1
                                                                $ rem_karty += 1
                                                                jump los_rem24_speedfight31
                                                            else:
                                                                if kostka == 7 and rem_brzuch == 0:
                                                                    $ rem_brzuch = 1
                                                                    $ rem_karty += 1
                                                                    jump los_rem24_speedfight31
                                                                else:
                                                                    if kostka == 8 and rem_potylice == 0:
                                                                        $ rem_potylice = 1
                                                                        $ rem_karty += 1
                                                                        jump los_rem24_speedfight31
                                                                    else:
                                                                        jump los_rem24_speedfight31

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ rem_mana -= 3
                                "{i}*Rem kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_potylice
                                hide p_kolano
                                jump end_speedfight31
                        
                        if rem_brzuch == 1 and rem_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ rem_shp_now -= 17
                                $ rem_karty -= 1
                                label los_rem25_speedfight31:
                                    if rem_karty == 4:
                                        $ rem_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and rem_skala == 0:
                                            $ rem_skala = 1
                                            $ rem_karty += 1
                                            jump los_rem25_speedfight31
                                        else:
                                            if kostka == 2 and rem_steeeeal == 0:
                                                $ rem_steeeeal = 1
                                                $ rem_karty += 1
                                                jump los_rem25_speedfight31
                                            else:
                                                if kostka == 3 and rem_drill == 0:
                                                    $ rem_drill = 1
                                                    $ rem_karty += 1
                                                    jump los_rem25_speedfight31
                                                else:
                                                    if kostka == 4 and rem_rece == 0:
                                                        $ rem_rece = 1
                                                        $ rem_karty += 1
                                                        jump los_rem25_speedfight31
                                                    else:
                                                        if kostka == 5 and rem_stopy == 0:
                                                            $ rem_stopy = 1
                                                            $ rem_karty += 1
                                                            jump los_rem25_speedfight31
                                                        else:
                                                            if kostka == 6 and rem_kolano == 0:
                                                                $ rem_kolano = 1
                                                                $ rem_karty += 1
                                                                jump los_rem25_speedfight31
                                                            else:
                                                                if kostka == 7 and rem_brzuch == 0:
                                                                    $ rem_brzuch = 1
                                                                    $ rem_karty += 1
                                                                    jump los_rem25_speedfight31
                                                                else:
                                                                    if kostka == 8 and rem_potylice == 0:
                                                                        $ rem_potylice = 1
                                                                        $ rem_karty += 1
                                                                        jump los_rem25_speedfight31
                                                                    else:
                                                                        jump los_rem25_speedfight31

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ rem_mana -= 5
                                "{i}*Rem kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_potylice
                                hide p_brzuch
                                jump end_speedfight31
                        
                        play sound "audio/sfx/potylice.mp3"
                        hide screen luszcz_karty_screen
                        show l_potylice
                        $ luszcz_mana -= 7
                        $ rem_shp_now -= 10
                        "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"
                        hide l_potylice
                        jump end_speedfight31

                "{b}Czekaj{/b}":
                    hide screen luszcz_karty_screen
                    jump end_speedfight31

    label end_speedfight31:
        if luszcz_hp_now <= 0:
            hide screen rem_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump przegranko_speedfight31
        
        if rem_shp_now <= 0:
            hide screen rem_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump wygranko_speedfight31
        
        if rem_tarcza > 0:
            $ rem_tarcza -= 1
        
        label ruch2_speedfight31:
            if rem_drill == 1 and rem_mana == 10:
                $ rem_karty -= 1
                label los_rem1_speedfight31:
                    if rem_karty == 4:
                        $ rem_drill = 2
                    else:
                        $ kostka = renpy.random.randint(1, 8)
                        if kostka == 1 and rem_skala == 0:
                            $ rem_skala = 1
                            $ rem_karty += 1
                            jump los_rem1_speedfight31
                        else:
                            if kostka == 2 and rem_steeeeal == 0:
                                $ rem_steeeeal = 1
                                $ rem_karty += 1
                                jump los_rem1_speedfight31
                            else:
                                if kostka == 3 and rem_drill == 0:
                                    $ rem_drill = 1
                                    $ rem_karty += 1
                                    jump los_rem1_speedfight31
                                else:
                                    if kostka == 4 and rem_rece == 0:
                                        $ rem_rece = 1
                                        $ rem_karty += 1
                                        jump los_rem1_speedfight31
                                    else:
                                        if kostka == 5 and rem_stopy == 0:
                                            $ rem_stopy = 1
                                            $ rem_karty += 1
                                            jump los_rem1_speedfight31
                                        else:
                                            if kostka == 6 and rem_kolano == 0:
                                                $ rem_kolano = 1
                                                $ rem_karty += 1
                                                jump los_rem1_speedfight31
                                            else:
                                                if kostka == 7 and rem_brzuch == 0:
                                                    $ rem_brzuch = 1
                                                    $ rem_karty += 1
                                                    jump los_rem1_speedfight31
                                                else:
                                                    if kostka == 8 and rem_potylice == 0:
                                                        $ rem_potylice = 1
                                                        $ rem_karty += 1
                                                        jump los_rem1_speedfight31
                                                    else:
                                                        jump los_rem1_speedfight31
                $ rem_zrodelko += 1
                $ rem_mana -= 10
                play sound "audio/sfx/drill.mp3"
                show p_drill
                "{i}*Rem użyła umięjetności ”Drill, baby, drill”*{/i}"
                hide p_drill
                jump start_speedfight31

            if rem_potylice == 1 and rem_mana >= 7:
                if rem_mana == 10:
                    $ rem_karty -= 1
                    label los_rem67_speedfight31:
                        if rem_karty == 4:
                            $ rem_potylice = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and rem_skala == 0:
                                $ rem_skala = 1
                                $ rem_karty += 1
                                jump los_rem67_speedfight31
                            else:
                                if kostka == 2 and rem_steeeeal == 0:
                                    $ rem_steeeeal = 1
                                    $ rem_karty += 1
                                    jump los_rem67_speedfight31
                                else:
                                    if kostka == 3 and rem_drill == 0:
                                        $ rem_drill = 1
                                        $ rem_karty += 1
                                        jump los_rem67_speedfight31
                                    else:
                                        if kostka == 4 and rem_rece == 0:
                                            $ rem_rece = 1
                                            $ rem_karty += 1
                                            jump los_rem67_speedfight31
                                        else:
                                            if kostka == 5 and rem_stopy == 0:
                                                $ rem_stopy = 1
                                                $ rem_karty += 1
                                                jump los_rem67_speedfight31
                                            else:
                                                if kostka == 6 and rem_kolano == 0:
                                                    $ rem_kolano = 1
                                                    $ rem_karty += 1
                                                    jump los_rem67_speedfight31
                                                else:
                                                    if kostka == 7 and rem_brzuch == 0:
                                                        $ rem_brzuch = 1
                                                        $ rem_karty += 1
                                                        jump los_rem67_speedfight31
                                                    else:
                                                        if kostka == 8 and rem_potylice == 0:
                                                            $ rem_potylice = 1
                                                            $ rem_karty += 1
                                                            jump los_rem67_speedfight31
                                                        else:
                                                            jump los_rem67_speedfight31

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_potylice
                        $ rem_mana -= 7
                        "{i}*Rem próbowała wykonać atak wymierzony w potylicę*{/i}"
                        hide p_potylice
                        jump start_speedfight31

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/potylice.mp3"
                        show p_potylice
                        $ rem_mana -= 7
                        $ luszcz_hp_now -= 10
                        "{i}*Rem wykonuje atak wymierzony w potylicę*{/i}"
                        hide p_potylice

                        jump start_speedfight31
                    else:
                        play sound "audio/sfx/potylice.mp3"
                        show p_potylice
                        $ rem_mana -= 7
                        "{i}*Rem wykonuje atak wymierzony w potylicę*{/i}"
                        show screen luszcz_karty_screen
                        label potylice1_speedfight31:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight31
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz85_speedfight31:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz85_speedfight31
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz85_speedfight31
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz85_speedfight31
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz85_speedfight31
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz85_speedfight31
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz85_speedfight31
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz85_speedfight31
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz85_speedfight31
                                                                            else:
                                                                                jump los_luszcz85_speedfight31

                                        $ rem_shp_now -= 1

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_potylice
                                        jump start_speedfight31
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight31
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz86_speedfight31:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz86_speedfight31
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz86_speedfight31
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz86_speedfight31
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz86_speedfight31
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz86_speedfight31
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz86_speedfight31
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz86_speedfight31
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz86_speedfight31
                                                                            else:
                                                                                jump los_luszcz86_speedfight31

                                        $ luszcz_hp_now -= 10

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_potylice
                                        jump start_speedfight31

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight31
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz87_speedfight31:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz87_speedfight31
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz87_speedfight31
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz87_speedfight31
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz87_speedfight31
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz87_speedfight31
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz87_speedfight31
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz87_speedfight31
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz87_speedfight31
                                                                            else:
                                                                                jump los_luszcz87_speedfight31

                                        $ luszcz_hp_now -= 17
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_potylice
                                        jump start_speedfight31
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight31
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz88_speedfight31:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz88_speedfight31
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz88_speedfight31
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz88_speedfight31
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz88_speedfight31
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz88_speedfight31
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz88_speedfight31
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz88_speedfight31
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz88_speedfight31
                                                                            else:
                                                                                jump los_luszcz88_speedfight31
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_potylice
                                        jump start_speedfight31

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/potylice.mp3"
                                    $ luszcz_hp_now -= 10
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_potylice

                                    jump start_speedfight31
                
                else:
                    if rem_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if rem_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ rem_karty -= 1
                        label los_rem68_speedfight31:
                            if rem_karty == 4:
                                $ rem_potylice = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and rem_skala == 0:
                                    $ rem_skala = 1
                                    $ rem_karty += 1
                                    jump los_rem68_speedfight31
                                else:
                                    if kostka == 2 and rem_steeeeal == 0:
                                        $ rem_steeeeal = 1
                                        $ rem_karty += 1
                                        jump los_rem68_speedfight31
                                    else:
                                        if kostka == 3 and rem_drill == 0:
                                            $ rem_drill = 1
                                            $ rem_karty += 1
                                            jump los_rem68_speedfight31
                                        else:
                                            if kostka == 4 and rem_rece == 0:
                                                $ rem_rece = 1
                                                $ rem_karty += 1
                                                jump los_rem68_speedfight31
                                            else:
                                                if kostka == 5 and rem_stopy == 0:
                                                    $ rem_stopy = 1
                                                    $ rem_karty += 1
                                                    jump los_rem68_speedfight31
                                                else:
                                                    if kostka == 6 and rem_kolano == 0:
                                                        $ rem_kolano = 1
                                                        $ rem_karty += 1
                                                        jump los_rem68_speedfight31
                                                    else:
                                                        if kostka == 7 and rem_brzuch == 0:
                                                            $ rem_brzuch = 1
                                                            $ rem_karty += 1
                                                            jump los_rem68_speedfight31
                                                        else:
                                                            if kostka == 8 and rem_potylice == 0:
                                                                $ rem_potylice = 1
                                                                $ rem_karty += 1
                                                                jump los_rem68_speedfight31
                                                            else:
                                                                jump los_rem68_speedfight31

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_potylice
                            $ rem_mana -= 7
                            "{i}*Rem próbowała wykonać atak wymierzony w potylicę*{/i}"
                            hide p_potylice
                            jump start_speedfight31

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/potylice.mp3"
                            show p_potylice
                            $ rem_mana -= 7
                            $ luszcz_hp_now -= 10
                            "{i}*Rem wykonuje atak wymierzony w potylicę*{/i}"
                            hide p_potylice

                            jump start_speedfight31
                        else:
                            play sound "audio/sfx/potylice.mp3"
                            show p_potylice
                            $ rem_mana -= 7
                            "{i}*Rem wykonuje atak wymierzony w potylicę*{/i}"
                            show screen luszcz_karty_screen
                            label potylice2_speedfight31:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight31
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz95_speedfight31:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz95_speedfight31
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz95_speedfight31
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz95_speedfight31
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz95_speedfight31
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz95_speedfight31
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz95_speedfight31
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz95_speedfight31
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz95_speedfight31
                                                                                else:
                                                                                    jump los_luszcz95_speedfight31

                                            $ rem_shp_now -= 1

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_potylice
                                            jump start_speedfight31
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight31
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz96_speedfight31:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz96_speedfight31
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz96_speedfight31
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz96_speedfight31
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz96_speedfight31
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz96_speedfight31
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz96_speedfight31
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz96_speedfight31
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz96_speedfight31
                                                                                else:
                                                                                    jump los_luszcz96_speedfight31

                                            $ luszcz_hp_now -= 10

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_potylice
                                            jump start_speedfight31

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight31
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz97_speedfight31:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz97_speedfight31
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz97_speedfight31
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz97_speedfight31
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz97_speedfight31
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz97_speedfight31
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz97_speedfight31
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz97_speedfight31
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz97_speedfight31
                                                                                else:
                                                                                    jump los_luszcz97_speedfight31

                                            $ luszcz_hp_now -= 17
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_potylice
                                            jump start_speedfight31
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight31
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz98_speedfight31:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz98_speedfight31
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz98_speedfight31
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz98_speedfight31
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz98_speedfight31
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz98_speedfight31
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz98_speedfight31
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz98_speedfight31
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz98_speedfight31
                                                                                else:
                                                                                    jump los_luszcz98_speedfight31
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_potylice
                                            jump start_speedfight31

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/potylice.mp3"
                                        $ luszcz_hp_now -= 10
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_potylice

                                        jump start_speedfight31

            if rem_brzuch == 1 and rem_mana >= 5:
                if rem_mana == 10:
                    $ rem_karty -= 1
                    label los_rem31_speedfight31:
                        if rem_karty == 4:
                            $ rem_brzuch = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and rem_skala == 0:
                                $ rem_skala = 1
                                $ rem_karty += 1
                                jump los_rem31_speedfight31
                            else:
                                if kostka == 2 and rem_steeeeal == 0:
                                    $ rem_steeeeal = 1
                                    $ rem_karty += 1
                                    jump los_rem31_speedfight31
                                else:
                                    if kostka == 3 and rem_drill == 0:
                                        $ rem_drill = 1
                                        $ rem_karty += 1
                                        jump los_rem31_speedfight31
                                    else:
                                        if kostka == 4 and rem_rece == 0:
                                            $ rem_rece = 1
                                            $ rem_karty += 1
                                            jump los_rem31_speedfight31
                                        else:
                                            if kostka == 5 and rem_stopy == 0:
                                                $ rem_stopy = 1
                                                $ rem_karty += 1
                                                jump los_rem31_speedfight31
                                            else:
                                                if kostka == 6 and rem_kolano == 0:
                                                    $ rem_kolano = 1
                                                    $ rem_karty += 1
                                                    jump los_rem31_speedfight31
                                                else:
                                                    if kostka == 7 and rem_brzuch == 0:
                                                        $ rem_brzuch = 1
                                                        $ rem_karty += 1
                                                        jump los_rem31_speedfight31
                                                    else:
                                                        if kostka == 8 and rem_potylice == 0:
                                                            $ rem_potylice = 1
                                                            $ rem_karty += 1
                                                            jump los_rem31_speedfight31
                                                        else:
                                                            jump los_rem31_speedfight31

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_brzuch
                        $ rem_mana -= 5
                        "{i}*Rem próbowała wykonać atak wymierzony w brzuch*{/i}"
                        hide p_brzuch
                        jump start_speedfight31

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/brzuch.mp3"
                        show p_brzuch
                        $ rem_mana -= 5
                        $ luszcz_hp_now -= 7
                        "{i}*Rem wykonuje atak wymierzony w brzuch*{/i}"
                        hide p_brzuch

                        jump start_speedfight31
                    else:
                        play sound "audio/sfx/brzuch.mp3"
                        show p_brzuch
                        $ rem_mana -= 5
                        "{i}*Rem wykonuje atak wymierzony w brzuch*{/i}"
                        show screen luszcz_karty_screen
                        label brzuch1_speedfight31:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight31
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz41_speedfight31:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz41_speedfight31
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz41_speedfight31
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz41_speedfight31
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz41_speedfight31
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz41_speedfight31
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz41_speedfight31
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz41_speedfight31
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz41_speedfight31
                                                                            else:
                                                                                jump los_luszcz41_speedfight31

                                        $ luszcz_hp_now -= 7

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_brzuch
                                        jump start_speedfight31
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight31
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz42_speedfight31:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz42_speedfight31
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz42_speedfight31
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz42_speedfight31
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz42_speedfight31
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz42_speedfight31
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz42_speedfight31
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz42_speedfight31
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz42_speedfight31
                                                                            else:
                                                                                jump los_luszcz42_speedfight31

                                        $ luszcz_hp_now -= 11

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_brzuch
                                        jump start_speedfight31

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight31
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz43_speedfight31:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz43_speedfight31
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz43_speedfight31
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz43_speedfight31
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz43_speedfight31
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz43_speedfight31
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz43_speedfight31
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz43_speedfight31
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz43_speedfight31
                                                                            else:
                                                                                jump los_luszcz43_speedfight31
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_brzuch
                                        jump start_speedfight31
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight31
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz44_speedfight31:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz44_speedfight31
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz44_speedfight31
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz44_speedfight31
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz44_speedfight31
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz44_speedfight31
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz44_speedfight31
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz44_speedfight31
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz44_speedfight31
                                                                            else:
                                                                                jump los_luszcz44_speedfight31

                                        $ rem_shp_now -= 10
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_brzuch
                                        jump start_speedfight31

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/brzuch.mp3"
                                    $ luszcz_hp_now -= 7
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_brzuch

                                    jump start_speedfight31
                
                else:
                    if rem_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if rem_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ rem_karty -= 1
                        label los_rem32_speedfight31:
                            if rem_karty == 4:
                                $ rem_brzuch = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and rem_skala == 0:
                                    $ rem_skala = 1
                                    $ rem_karty += 1
                                    jump los_rem32_speedfight31
                                else:
                                    if kostka == 2 and rem_steeeeal == 0:
                                        $ rem_steeeeal = 1
                                        $ rem_karty += 1
                                        jump los_rem32_speedfight31
                                    else:
                                        if kostka == 3 and rem_drill == 0:
                                            $ rem_drill = 1
                                            $ rem_karty += 1
                                            jump los_rem32_speedfight31
                                        else:
                                            if kostka == 4 and rem_rece == 0:
                                                $ rem_rece = 1
                                                $ rem_karty += 1
                                                jump los_rem32_speedfight31
                                            else:
                                                if kostka == 5 and rem_stopy == 0:
                                                    $ rem_stopy = 1
                                                    $ rem_karty += 1
                                                    jump los_rem32_speedfight31
                                                else:
                                                    if kostka == 6 and rem_kolano == 0:
                                                        $ rem_kolano = 1
                                                        $ rem_karty += 1
                                                        jump los_rem32_speedfight31
                                                    else:
                                                        if kostka == 7 and rem_brzuch == 0:
                                                            $ rem_brzuch = 1
                                                            $ rem_karty += 1
                                                            jump los_rem32_speedfight31
                                                        else:
                                                            if kostka == 8 and rem_potylice == 0:
                                                                $ rem_potylice = 1
                                                                $ rem_karty += 1
                                                                jump los_rem32_speedfight31
                                                            else:
                                                                jump los_rem32_speedfight31

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_brzuch
                            $ rem_mana -= 5
                            "{i}*Rem próbowała wykonać atak wymierzony w brzuch*{/i}"
                            hide p_brzuch
                            jump start_speedfight31

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/brzuch.mp3"
                            show p_brzuch
                            $ rem_mana -= 5
                            $ luszcz_hp_now -= 7
                            "{i}*Rem wykonuje atak wymierzony w brzuch*{/i}"
                            hide p_brzuch

                            jump start_speedfight31
                        else:
                            play sound "audio/sfx/brzuch.mp3"
                            show p_brzuch
                            $ rem_mana -= 5
                            "{i}*Rem wykonuje atak wymierzony w brzuch*{/i}"
                            show screen luszcz_karty_screen
                            label brzuch2_speedfight31:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight31
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz51_speedfight31:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz51_speedfight31
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz51_speedfight31
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz51_speedfight31
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz51_speedfight31
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz51_speedfight31
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz51_speedfight31
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz51_speedfight31
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz51_speedfight31
                                                                                else:
                                                                                    jump los_luszcz51_speedfight31

                                            $ luszcz_hp_now -= 7

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_brzuch
                                            jump start_speedfight31
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight31
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz52_speedfight31:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz52_speedfight31
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz52_speedfight31
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz52_speedfight31
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz52_speedfight31
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz52_speedfight31
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz52_speedfight31
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz52_speedfight31
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz52_speedfight31
                                                                                else:
                                                                                    jump los_luszcz52_speedfight31

                                            $ luszcz_hp_now -= 11

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_brzuch
                                            jump start_speedfight31

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight31
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz53_speedfight31:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz53_speedfight31
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz53_speedfight31
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz53_speedfight31
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz53_speedfight31
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz53_speedfight31
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz53_speedfight31
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz53_speedfight31
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz53_speedfight31
                                                                                else:
                                                                                    jump los_luszcz53_speedfight31
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_brzuch
                                            jump start_speedfight31
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight31
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz54_speedfight31:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz54_speedfight31
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz54_speedfight31
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz54_speedfight31
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz54_speedfight31
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz54_speedfight31
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz54_speedfight31
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz54_speedfight31
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz54_speedfight31
                                                                                else:
                                                                                    jump los_luszcz54_speedfight31

                                            $ rem_shp_now -= 10
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_brzuch
                                            jump start_speedfight31

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/brzuch.mp3"
                                        $ luszcz_hp_now -= 7
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_brzuch

                                        jump start_speedfight31

            if rem_rece == 1 and rem_mana >= 8 and rem_shp_now + 6 <= rem_shp:
                if rem_mana == 10:
                    $ rem_karty -= 1
                    label los_rem6_speedfight31:
                        if rem_karty == 4:
                            $ rem_rece = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and rem_skala == 0:
                                $ rem_skala = 1
                                $ rem_karty += 1
                                jump los_rem6_speedfight31
                            else:
                                if kostka == 2 and rem_steeeeal == 0:
                                    $ rem_steeeeal = 1
                                    $ rem_karty += 1
                                    jump los_rem6_speedfight31
                                else:
                                    if kostka == 3 and rem_drill == 0:
                                        $ rem_drill = 1
                                        $ rem_karty += 1
                                        jump los_rem6_speedfight31
                                    else:
                                        if kostka == 4 and rem_rece == 0:
                                            $ rem_rece = 1
                                            $ rem_karty += 1
                                            jump los_rem6_speedfight31
                                        else:
                                            if kostka == 5 and rem_stopy == 0:
                                                $ rem_stopy = 1
                                                $ rem_karty += 1
                                                jump los_rem6_speedfight31
                                            else:
                                                if kostka == 6 and rem_kolano == 0:
                                                    $ rem_kolano = 1
                                                    $ rem_karty += 1
                                                    jump los_rem6_speedfight31
                                                else:
                                                    if kostka == 7 and rem_brzuch == 0:
                                                        $ rem_brzuch = 1
                                                        $ rem_karty += 1
                                                        jump los_rem6_speedfight31
                                                    else:
                                                        if kostka == 8 and rem_potylice == 0:
                                                            $ rem_potylice = 1
                                                            $ rem_karty += 1
                                                            jump los_rem6_speedfight31
                                                        else:
                                                            jump los_rem6_speedfight31

                    if rem_shp_now + 4 > rem_shp:
                        $ rem_shp_now = rem_shp
                    else:
                        $ rem_shp_now += 4
                    $ rem_mana -= 8
                    play sound "audio/sfx/heal.mp3"
                    show p_rece
                    "{i}*Rem użyła umięjetności ”Ręce, które leczą”*{/i}"
                    hide p_rece
                    jump start_speedfight31
                
                else:
                    if rem_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if rem_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ rem_karty -= 1
                        label los_rem7_speedfight31:
                            if rem_karty == 4:
                                $ rem_rece = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and rem_skala == 0:
                                    $ rem_skala = 1
                                    $ rem_karty += 1
                                    jump los_rem7_speedfight31
                                else:
                                    if kostka == 2 and rem_steeeeal == 0:
                                        $ rem_steeeeal = 1
                                        $ rem_karty += 1
                                        jump los_rem7_speedfight31
                                    else:
                                        if kostka == 3 and rem_drill == 0:
                                            $ rem_drill = 1
                                            $ rem_karty += 1
                                            jump los_rem7_speedfight31
                                        else:
                                            if kostka == 4 and rem_rece == 0:
                                                $ rem_rece = 1
                                                $ rem_karty += 1
                                                jump los_rem7_speedfight31
                                            else:
                                                if kostka == 5 and rem_stopy == 0:
                                                    $ rem_stopy = 1
                                                    $ rem_karty += 1
                                                    jump los_rem7_speedfight31
                                                else:
                                                    if kostka == 6 and rem_kolano == 0:
                                                        $ rem_kolano = 1
                                                        $ rem_karty += 1
                                                        jump los_rem7_speedfight31
                                                    else:
                                                        if kostka == 7 and rem_brzuch == 0:
                                                            $ rem_brzuch = 1
                                                            $ rem_karty += 1
                                                            jump los_rem7_speedfight31
                                                        else:
                                                            if kostka == 8 and rem_potylice == 0:
                                                                $ rem_potylice = 1
                                                                $ rem_karty += 1
                                                                jump los_rem7_speedfight31
                                                            else:
                                                                jump los_rem7_speedfight31
                        if rem_shp_now + 4 > rem_shp:
                            $ rem_shp_now = rem_shp
                        else:
                            $ rem_shp_now += 4
                        $ rem_mana -= 8
                        play sound "audio/sfx/heal.mp3"
                        show p_rece
                        "{i}*Rem użyła umięjetności ”Ręce, które leczą”*{/i}"
                        hide p_rece
                        jump start_speedfight31

            if rem_kolano == 1 and rem_mana >= 3:
                if rem_mana == 10:
                    $ rem_karty -= 1
                    label los_rem26_speedfight31:
                        if rem_karty == 4:
                            $ rem_kolano = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and rem_skala == 0:
                                $ rem_skala = 1
                                $ rem_karty += 1
                                jump los_rem26_speedfight31
                            else:
                                if kostka == 2 and rem_steeeeal == 0:
                                    $ rem_steeeeal = 1
                                    $ rem_karty += 1
                                    jump los_rem26_speedfight31
                                else:
                                    if kostka == 3 and rem_drill == 0:
                                        $ rem_drill = 1
                                        $ rem_karty += 1
                                        jump los_rem26_speedfight31
                                    else:
                                        if kostka == 4 and rem_rece == 0:
                                            $ rem_rece = 1
                                            $ rem_karty += 1
                                            jump los_rem26_speedfight31
                                        else:
                                            if kostka == 5 and rem_stopy == 0:
                                                $ rem_stopy = 1
                                                $ rem_karty += 1
                                                jump los_rem26_speedfight31
                                            else:
                                                if kostka == 6 and rem_kolano == 0:
                                                    $ rem_kolano = 1
                                                    $ rem_karty += 1
                                                    jump los_rem26_speedfight31
                                                else:
                                                    if kostka == 7 and rem_brzuch == 0:
                                                        $ rem_brzuch = 1
                                                        $ rem_karty += 1
                                                        jump los_rem26_speedfight31
                                                    else:
                                                        if kostka == 8 and rem_potylice == 0:
                                                            $ rem_potylice = 1
                                                            $ rem_karty += 1
                                                            jump los_rem26_speedfight31
                                                        else:
                                                            jump los_rem26_speedfight31

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_kolano
                        $ rem_mana -= 3
                        "{i}*Rem próbowała wykonać atak wymierzony w kolano*{/i}"
                        hide p_kolano
                        jump start_speedfight31

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/kolano.mp3"
                        show p_kolano
                        $ rem_mana -= 3
                        $ luszcz_hp_now -= 4
                        "{i}*Rem wykonuje atak wymierzony w kolano*{/i}"
                        hide p_kolano

                        jump start_speedfight31
                    else:
                        play sound "audio/sfx/kolano.mp3"
                        show p_kolano
                        $ rem_mana -= 3
                        "{i}*Rem wykonuje atak wymierzony w kolano*{/i}"
                        show screen luszcz_karty_screen
                        label kolano1_speedfight31:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight31
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz103_speedfight31:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz103_speedfight31
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz103_speedfight31
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz103_speedfight31
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz103_speedfight31
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz103_speedfight31
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz103_speedfight31
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz103_speedfight31
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz103_speedfight31
                                                                            else:
                                                                                jump los_luszcz103_speedfight31

                                        $ luszcz_hp_now -= 5

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_kolano
                                        jump start_speedfight31
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight31
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz104_speedfight31:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz104_speedfight31
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz104_speedfight31
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz104_speedfight31
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz104_speedfight31
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz104_speedfight31
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz104_speedfight31
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz104_speedfight31
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz104_speedfight31
                                                                            else:
                                                                                jump los_luszcz104_speedfight31

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_kolano
                                        jump start_speedfight31

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight31
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz105_speedfight31:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz105_speedfight31
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz105_speedfight31
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz105_speedfight31
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz105_speedfight31
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz105_speedfight31
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz105_speedfight31
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz105_speedfight31
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz105_speedfight31
                                                                            else:
                                                                                jump los_luszcz105_speedfight31

                                        $ rem_shp_now -= 7
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_kolano
                                        jump start_speedfight31
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight31
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz106_speedfight31:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz106_speedfight31
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz106_speedfight31
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz106_speedfight31
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz106_speedfight31
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz106_speedfight31
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz106_speedfight31
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz106_speedfight31
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz106_speedfight31
                                                                            else:
                                                                                jump los_luszcz106_speedfight31

                                        $ luszcz_hp_now -= 4
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_kolano
                                        jump start_speedfight31

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/kolano.mp3"
                                    $ luszcz_hp_now -= 4
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_kolano

                                    jump start_speedfight31
                
                else:
                    if rem_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if rem_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ rem_karty -= 1
                        label los_rem27_speedfight31:
                            if rem_karty == 4:
                                $ rem_kolano = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and rem_skala == 0:
                                    $ rem_skala = 1
                                    $ rem_karty += 1
                                    jump los_rem27_speedfight31
                                else:
                                    if kostka == 2 and rem_steeeeal == 0:
                                        $ rem_steeeeal = 1
                                        $ rem_karty += 1
                                        jump los_rem27_speedfight31
                                    else:
                                        if kostka == 3 and rem_drill == 0:
                                            $ rem_drill = 1
                                            $ rem_karty += 1
                                            jump los_rem27_speedfight31
                                        else:
                                            if kostka == 4 and rem_rece == 0:
                                                $ rem_rece = 1
                                                $ rem_karty += 1
                                                jump los_rem27_speedfight31
                                            else:
                                                if kostka == 5 and rem_stopy == 0:
                                                    $ rem_stopy = 1
                                                    $ rem_karty += 1
                                                    jump los_rem27_speedfight31
                                                else:
                                                    if kostka == 6 and rem_kolano == 0:
                                                        $ rem_kolano = 1
                                                        $ rem_karty += 1
                                                        jump los_rem27_speedfight31
                                                    else:
                                                        if kostka == 7 and rem_brzuch == 0:
                                                            $ rem_brzuch = 1
                                                            $ rem_karty += 1
                                                            jump los_rem27_speedfight31
                                                        else:
                                                            if kostka == 8 and rem_potylice == 0:
                                                                $ rem_potylice = 1
                                                                $ rem_karty += 1
                                                                jump los_rem27_speedfight31
                                                            else:
                                                                jump los_rem27_speedfight31

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_kolano
                            $ rem_mana -= 3
                            "{i}*Rem próbowała wykonać atak wymierzony w kolano*{/i}"
                            hide p_kolano
                            jump start_speedfight31

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/kolano.mp3"
                            show p_kolano
                            $ rem_mana -= 3
                            $ luszcz_hp_now -= 4
                            "{i}*Rem wykonuje atak wymierzony w kolano*{/i}"
                            hide p_kolano

                            jump start_speedfight31
                        else:
                            play sound "audio/sfx/kolano.mp3"
                            show p_kolano
                            $ rem_mana -= 3
                            "{i}*Rem wykonuje atak wymierzony w kolano*{/i}"
                            show screen luszcz_karty_screen
                            label kolano2_speedfight31:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight31
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz30_speedfight31:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz30_speedfight31
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz30_speedfight31
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz30_speedfight31
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz30_speedfight31
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz30_speedfight31
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz30_speedfight31
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz30_speedfight31
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz30_speedfight31
                                                                                else:
                                                                                    jump los_luszcz30_speedfight31

                                            $ luszcz_hp_now -= 5

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_kolano
                                            jump start_speedfight31
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight31
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz31_speedfight31:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz31_speedfight31
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz31_speedfight31
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz31_speedfight31
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz31_speedfight31
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz31_speedfight31
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz31_speedfight31
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz31_speedfight31
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz31_speedfight31
                                                                                else:
                                                                                    jump los_luszcz31_speedfight31

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_kolano
                                            jump start_speedfight31

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight31
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz32_speedfight31:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz32_speedfight31
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz32_speedfight31
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz32_speedfight31
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz32_speedfight31
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz32_speedfight31
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz32_speedfight31
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz32_speedfight31
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz32_speedfight31
                                                                                else:
                                                                                    jump los_luszcz32_speedfight31

                                            $ rem_shp_now -= 7
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_kolano
                                            jump start_speedfight31
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight31
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz33_speedfight31:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz33_speedfight31
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz33_speedfight31
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz33_speedfight31
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz33_speedfight31
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz33_speedfight31
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz33_speedfight31
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz33_speedfight31
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz33_speedfight31
                                                                                else:
                                                                                    jump los_luszcz33_speedfight31

                                            $ luszcz_hp_now -= 4
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_kolano
                                            jump start_speedfight31

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/kolano.mp3"
                                        $ luszcz_hp_now -= 4
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_kolano

                                        jump start_speedfight31

            if rem_steeeeal == 1 and rem_mana >= 3 and luszcz_mana >= 4:
                if rem_mana == 10:
                    $ rem_karty -= 1
                    label los_rem4_speedfight31:
                        if rem_karty == 4:
                            $ rem_steeeeal = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and rem_skala == 0:
                                $ rem_skala = 1
                                $ rem_karty += 1
                                jump los_rem4_speedfight31
                            else:
                                if kostka == 2 and rem_steeeeal == 0:
                                    $ rem_steeeeal = 1
                                    $ rem_karty += 1
                                    jump los_rem4_speedfight31
                                else:
                                    if kostka == 3 and rem_drill == 0:
                                        $ rem_drill = 1
                                        $ rem_karty += 1
                                        jump los_rem4_speedfight31
                                    else:
                                        if kostka == 4 and rem_rece == 0:
                                            $ rem_rece = 1
                                            $ rem_karty += 1
                                            jump los_rem4_speedfight31
                                        else:
                                            if kostka == 5 and rem_stopy == 0:
                                                $ rem_stopy = 1
                                                $ rem_karty += 1
                                                jump los_rem4_speedfight31
                                            else:
                                                if kostka == 6 and rem_kolano == 0:
                                                    $ rem_kolano = 1
                                                    $ rem_karty += 1
                                                    jump los_rem4_speedfight31
                                                else:
                                                    if kostka == 7 and rem_brzuch == 0:
                                                        $ rem_brzuch = 1
                                                        $ rem_karty += 1
                                                        jump los_rem4_speedfight31
                                                    else:
                                                        if kostka == 8 and rem_potylice == 0:
                                                            $ rem_potylice = 1
                                                            $ rem_karty += 1
                                                            jump los_rem4_speedfight31
                                                        else:
                                                            jump los_rem4_speedfight31

                    if rem_mana + luszcz_mana // 2 <= 10:
                        $ rem_mana = rem_mana + luszcz_mana // 2
                    else:
                        $ rem_mana = 10
                    
                    $ luszcz_mana = luszcz_mana // 2
                    $ rem_mana -= 3
                    play sound "audio/sfx/steal.mp3"
                    show p_steeeeal
                    "{i}*Rem użyła umięjetności ”Steeeeal”*{/i}"
                    hide p_steeeeal
                    jump start_speedfight31
                
                else:
                    if rem_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if rem_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ rem_karty -= 1
                        label los_rem5_speedfight31:
                            if rem_karty == 4:
                                $ rem_steeeeal = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and rem_skala == 0:
                                    $ rem_skala = 1
                                    $ rem_karty += 1
                                    jump los_rem5_speedfight31
                                else:
                                    if kostka == 2 and rem_steeeeal == 0:
                                        $ rem_steeeeal = 1
                                        $ rem_karty += 1
                                        jump los_rem5_speedfight31
                                    else:
                                        if kostka == 3 and rem_drill == 0:
                                            $ rem_drill = 1
                                            $ rem_karty += 1
                                            jump los_rem5_speedfight31
                                        else:
                                            if kostka == 4 and rem_rece == 0:
                                                $ rem_rece = 1
                                                $ rem_karty += 1
                                                jump los_rem5_speedfight31
                                            else:
                                                if kostka == 5 and rem_stopy == 0:
                                                    $ rem_stopy = 1
                                                    $ rem_karty += 1
                                                    jump los_rem5_speedfight31
                                                else:
                                                    if kostka == 6 and rem_kolano == 0:
                                                        $ rem_kolano = 1
                                                        $ rem_karty += 1
                                                        jump los_rem5_speedfight31
                                                    else:
                                                        if kostka == 7 and rem_brzuch == 0:
                                                            $ rem_brzuch = 1
                                                            $ rem_karty += 1
                                                            jump los_rem5_speedfight31
                                                        else:
                                                            if kostka == 8 and rem_potylice == 0:
                                                                $ rem_potylice = 1
                                                                $ rem_karty += 1
                                                                jump los_rem5_speedfight31
                                                            else:
                                                                jump los_rem5_speedfight31
                        if rem_mana + luszcz_mana // 2 <= 10:
                            $ rem_mana = rem_mana + luszcz_mana // 2
                        else:
                            $ rem_mana = 10
                        
                        $ luszcz_mana = luszcz_mana // 2
                        $ rem_mana -= 3
                        play sound "audio/sfx/steal.mp3"
                        show p_steeeeal
                        "{i}*Rem użyła umięjetności ”Steeeeal”*{/i}"
                        hide p_steeeeal
                        jump start_speedfight31
            
            if rem_stopy == 1 and rem_mana >= 1:
                if rem_mana == 10:
                    $ rem_karty -= 1
                    label los_rem8_speedfight31:
                        if rem_karty == 4:
                            $ rem_stopy = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and rem_skala == 0:
                                $ rem_skala = 1
                                $ rem_karty += 1
                                jump los_rem8_speedfight31
                            else:
                                if kostka == 2 and rem_steeeeal == 0:
                                    $ rem_steeeeal = 1
                                    $ rem_karty += 1
                                    jump los_rem8_speedfight31
                                else:
                                    if kostka == 3 and rem_drill == 0:
                                        $ rem_drill = 1
                                        $ rem_karty += 1
                                        jump los_rem8_speedfight31
                                    else:
                                        if kostka == 4 and rem_rece == 0:
                                            $ rem_rece = 1
                                            $ rem_karty += 1
                                            jump los_rem8_speedfight31
                                        else:
                                            if kostka == 5 and rem_stopy == 0:
                                                $ rem_stopy = 1
                                                $ rem_karty += 1
                                                jump los_rem8_speedfight31
                                            else:
                                                if kostka == 6 and rem_kolano == 0:
                                                    $ rem_kolano = 1
                                                    $ rem_karty += 1
                                                    jump los_rem8_speedfight31
                                                else:
                                                    if kostka == 7 and rem_brzuch == 0:
                                                        $ rem_brzuch = 1
                                                        $ rem_karty += 1
                                                        jump los_rem8_speedfight31
                                                    else:
                                                        if kostka == 8 and rem_potylice == 0:
                                                            $ rem_potylice = 1
                                                            $ rem_karty += 1
                                                            jump los_rem8_speedfight31
                                                        else:
                                                            jump los_rem8_speedfight31

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_stopy
                        $ rem_mana -= 1
                        "{i}*Rem próbowała wykonać atak wymierzony w stopy*{/i}"
                        hide p_stopy
                        jump start_speedfight31

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/stopy.mp3"
                        show p_stopy
                        $ rem_mana -= 1
                        $ luszcz_hp_now -= 1
                        "{i}*Rem wykonuje atak wymierzony w stopy*{/i}"
                        hide p_stopy

                        jump start_speedfight31
                    else:
                        play sound "audio/sfx/stopy.mp3"
                        show p_stopy
                        $ rem_mana -= 1
                        "{i}*Rem wykonuje atak wymierzony w stopy*{/i}"
                        show screen luszcz_karty_screen
                        label stopy1_speedfight31:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight31
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz9_speedfight31:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz9_speedfight31
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz9_speedfight31
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz9_speedfight31
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz9_speedfight31
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz9_speedfight31
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz9_speedfight31
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz9_speedfight31
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz9_speedfight31
                                                                            else:
                                                                                jump los_luszcz9_speedfight31

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_stopy
                                        jump start_speedfight31
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight31
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz10_speedfight31:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz10_speedfight31
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz10_speedfight31
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz10_speedfight31
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz10_speedfight31
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz10_speedfight31
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz10_speedfight31
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz10_speedfight31
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz10_speedfight31
                                                                            else:
                                                                                jump los_luszcz10_speedfight31

                                        $ rem_shp_now -= 4

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_stopy
                                        jump start_speedfight31

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight31
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz11_speedfight31:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz11_speedfight31
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz11_speedfight31
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz11_speedfight31
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz11_speedfight31
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz11_speedfight31
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz11_speedfight31
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz11_speedfight31
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz11_speedfight31
                                                                            else:
                                                                                jump los_luszcz11_speedfight31

                                        $ luszcz_hp_now -= 1
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_stopy
                                        jump start_speedfight31
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight31
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz12_speedfight31:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz12_speedfight31
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz12_speedfight31
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz12_speedfight31
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz12_speedfight31
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz12_speedfight31
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz12_speedfight31
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz12_speedfight31
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz12_speedfight31
                                                                            else:
                                                                                jump los_luszcz12_speedfight31

                                        $ luszcz_hp_now -= 11
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_stopy
                                        jump start_speedfight31

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/stopy.mp3"
                                    $ luszcz_hp_now -= 1
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_stopy

                                    jump start_speedfight31
                
                else:
                    if rem_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if rem_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ rem_karty -= 1
                        label los_rem9_speedfight31:
                            if rem_karty == 4:
                                $ rem_stopy = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and rem_skala == 0:
                                    $ rem_skala = 1
                                    $ rem_karty += 1
                                    jump los_rem9_speedfight31
                                else:
                                    if kostka == 2 and rem_steeeeal == 0:
                                        $ rem_steeeeal = 1
                                        $ rem_karty += 1
                                        jump los_rem9_speedfight31
                                    else:
                                        if kostka == 3 and rem_drill == 0:
                                            $ rem_drill = 1
                                            $ rem_karty += 1
                                            jump los_rem9_speedfight31
                                        else:
                                            if kostka == 4 and rem_rece == 0:
                                                $ rem_rece = 1
                                                $ rem_karty += 1
                                                jump los_rem9_speedfight31
                                            else:
                                                if kostka == 5 and rem_stopy == 0:
                                                    $ rem_stopy = 1
                                                    $ rem_karty += 1
                                                    jump los_rem9_speedfight31
                                                else:
                                                    if kostka == 6 and rem_kolano == 0:
                                                        $ rem_kolano = 1
                                                        $ rem_karty += 1
                                                        jump los_rem9_speedfight31
                                                    else:
                                                        if kostka == 7 and rem_brzuch == 0:
                                                            $ rem_brzuch = 1
                                                            $ rem_karty += 1
                                                            jump los_rem9_speedfight31
                                                        else:
                                                            if kostka == 8 and rem_potylice == 0:
                                                                $ rem_potylice = 1
                                                                $ rem_karty += 1
                                                                jump los_rem9_speedfight31
                                                            else:
                                                                jump los_rem9_speedfight31

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_stopy
                            $ rem_mana -= 1
                            "{i}*Rem próbowała wykonać atak wymierzony w stopy*{/i}"
                            hide p_stopy
                            jump start_speedfight31

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/stopy.mp3"
                            show p_stopy
                            $ rem_mana -= 1
                            $ luszcz_hp_now -= 1
                            "{i}*Rem wykonuje atak wymierzony w stopy*{/i}"
                            hide p_stopy

                            jump start_speedfight31
                        else:
                            play sound "audio/sfx/stopy.mp3"
                            show p_stopy
                            $ rem_mana -= 1
                            "{i}*Rem wykonuje atak wymierzony w stopy*{/i}"
                            show screen luszcz_karty_screen
                            label stopy2_speedfight31:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight31
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz13_speedfight31:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz13_speedfight31
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz13_speedfight31
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz13_speedfight31
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz13_speedfight31
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz13_speedfight31
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz13_speedfight31
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz13_speedfight31
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz13_speedfight31
                                                                                else:
                                                                                    jump los_luszcz13_speedfight31

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_stopy
                                            jump start_speedfight31
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight31
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz14_speedfight31:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz14_speedfight31
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz14_speedfight31
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz14_speedfight31
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz14_speedfight31
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz14_speedfight31
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz14_speedfight31
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz14_speedfight31
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz14_speedfight31
                                                                                else:
                                                                                    jump los_luszcz14_speedfight31

                                            $ rem_shp_now -= 4

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_stopy
                                            jump start_speedfight31

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight31
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz15_speedfight31:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz15_speedfight31
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz15_speedfight31
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz15_speedfight31
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz15_speedfight31
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz15_speedfight31
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz15_speedfight31
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz15_speedfight31
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz15_speedfight31
                                                                                else:
                                                                                    jump los_luszcz15_speedfight31

                                            $ luszcz_hp_now -= 1
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_stopy
                                            jump start_speedfight31
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight31
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz16_speedfight31:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz16_speedfight31
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz16_speedfight31
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz16_speedfight31
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz16_speedfight31
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz16_speedfight31
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz16_speedfight31
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz16_speedfight31
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz16_speedfight31
                                                                                else:
                                                                                    jump los_luszcz16_speedfight31

                                            $ luszcz_hp_now -= 11
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_stopy
                                            jump start_speedfight31

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/stopy.mp3"
                                        $ luszcz_hp_now -= 1
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_stopy

                                        jump start_speedfight31

            if rem_skala == 1 and rem_mana >= 4:
                if rem_mana == 10:
                    $ rem_karty -= 1
                    label los_rem2_speedfight31:
                        if rem_karty == 4:
                            $ rem_skala = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and rem_skala == 0:
                                $ rem_skala = 1
                                $ rem_karty += 1
                                jump los_rem2_speedfight31
                            else:
                                if kostka == 2 and rem_steeeeal == 0:
                                    $ rem_steeeeal = 1
                                    $ rem_karty += 1
                                    jump los_rem2_speedfight31
                                else:
                                    if kostka == 3 and rem_drill == 0:
                                        $ rem_drill = 1
                                        $ rem_karty += 1
                                        jump los_rem2_speedfight31
                                    else:
                                        if kostka == 4 and rem_rece == 0:
                                            $ rem_rece = 1
                                            $ rem_karty += 1
                                            jump los_rem2_speedfight31
                                        else:
                                            if kostka == 5 and rem_stopy == 0:
                                                $ rem_stopy = 1
                                                $ rem_karty += 1
                                                jump los_rem2_speedfight31
                                            else:
                                                if kostka == 6 and rem_kolano == 0:
                                                    $ rem_kolano = 1
                                                    $ rem_karty += 1
                                                    jump los_rem2_speedfight31
                                                else:
                                                    if kostka == 7 and rem_brzuch == 0:
                                                        $ rem_brzuch = 1
                                                        $ rem_karty += 1
                                                        jump los_rem2_speedfight31
                                                    else:
                                                        if kostka == 8 and rem_potylice == 0:
                                                            $ rem_potylice = 1
                                                            $ rem_karty += 1
                                                            jump los_rem2_speedfight31
                                                        else:
                                                            jump los_rem2_speedfight31
                    $ rem_tarcza = 3
                    $ rem_mana -= 4
                    play sound "audio/sfx/shield.mp3"
                    show p_skala
                    "{i}*Rem użyła umięjetności ”Twardy jak Skała”*{/i}"
                    hide p_skala
                    jump start_speedfight31
                
                else:
                    if rem_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if rem_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ rem_karty -= 1
                        label los_rem3_speedfight31:
                            if rem_karty == 4:
                                $ rem_skala = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and rem_skala == 0:
                                    $ rem_skala = 1
                                    $ rem_karty += 1
                                    jump los_rem3_speedfight31
                                else:
                                    if kostka == 2 and rem_steeeeal == 0:
                                        $ rem_steeeeal = 1
                                        $ rem_karty += 1
                                        jump los_rem3_speedfight31
                                    else:
                                        if kostka == 3 and rem_drill == 0:
                                            $ rem_drill = 1
                                            $ rem_karty += 1
                                            jump los_rem3_speedfight31
                                        else:
                                            if kostka == 4 and rem_rece == 0:
                                                $ rem_rece = 1
                                                $ rem_karty += 1
                                                jump los_rem3_speedfight31
                                            else:
                                                if kostka == 5 and rem_stopy == 0:
                                                    $ rem_stopy = 1
                                                    $ rem_karty += 1
                                                    jump los_rem3_speedfight31
                                                else:
                                                    if kostka == 6 and rem_kolano == 0:
                                                        $ rem_kolano = 1
                                                        $ rem_karty += 1
                                                        jump los_rem3_speedfight31
                                                    else:
                                                        if kostka == 7 and rem_brzuch == 0:
                                                            $ rem_brzuch = 1
                                                            $ rem_karty += 1
                                                            jump los_rem3_speedfight31
                                                        else:
                                                            if kostka == 8 and rem_potylice == 0:
                                                                $ rem_potylice = 1
                                                                $ rem_karty += 1
                                                                jump los_rem3_speedfight31
                                                            else:
                                                                jump los_rem3_speedfight31
                        $ rem_tarcza = 3
                        $ rem_mana -= 4
                        play sound "audio/sfx/shield.mp3"
                        show p_skala
                        "{i}*Rem użyła umięjetności ”Twardy jak Skała”*{/i}"
                        hide p_skala
                        jump start_speedfight31

            jump start_speedfight31