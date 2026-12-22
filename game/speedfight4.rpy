label speedfight41_stats:
    default faris_shp = 40
    default faris_shp_now = faris_shp
    default faris_karty = 0
    default faris_mana = 0
    default faris_zrodelko = 1
    default faris_tarcza = 0

    default faris_skala = 0
    default faris_steeeeal = 0
    default faris_drill = 0
    default faris_rece = 0
    default faris_stopy = 0
    default faris_kolano = 0
    default faris_brzuch = 0
    default faris_potylice = 0
    

label speedfight41:
    label wybor_speedfight41:
        play music "audio/music/faris_fight.mp3"
        scene bg bal15
        show faris fight zorder 10 at wrog3
        show screen faris_speedstats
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

        $ faris_shp_now = faris_shp
        $ faris_mana = 0
        $ faris_zrodelko = 1
        $ faris_karty = 0
        $ faris_tarcza = 0

        $ faris_skala = 0
        $ faris_steeeeal = 0
        $ faris_drill = 0
        $ faris_rece = 0
        $ faris_stopy = 0
        $ faris_kolano = 0
        $ faris_brzuch = 0
        $ faris_potylice = 0

        if przebranie == 1:
            show luszcz fight1 zorder 10 at sojusznik3
        else:
            if przebranie == 2:
                show luszcz fight2 zorder 10 at sojusznik3
            else:
                show luszcz fight3 zorder 10 at sojusznik3

        burmistrz "Zaczynajmny!"

        label los_luszcz_speedfight41:
            if luszcz_karty == 4:
                jump los_faris_speedfight41
            else:
                $ kostka = renpy.random.randint(1, 8)
                if kostka == 1 and luszcz_skala == 0:
                    $ luszcz_skala = 1
                    $ luszcz_karty += 1
                    jump los_luszcz_speedfight41
                else:
                    if kostka == 2 and luszcz_steeeeal == 0:
                        $ luszcz_steeeeal = 1
                        $ luszcz_karty += 1
                        jump los_luszcz_speedfight41
                    else:
                        if kostka == 3 and luszcz_drill == 0:
                            $ luszcz_drill = 1
                            $ luszcz_karty += 1
                            jump los_luszcz_speedfight41
                        else:
                            if kostka == 4 and luszcz_rece == 0:
                                $ luszcz_rece = 1
                                $ luszcz_karty += 1
                                jump los_luszcz_speedfight41
                            else:
                                if kostka == 5 and luszcz_stopy == 0:
                                    $ luszcz_stopy = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz_speedfight41
                                else:
                                    if kostka == 6 and luszcz_kolano == 0:
                                        $ luszcz_kolano = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz_speedfight41
                                    else:
                                        if kostka == 7 and luszcz_brzuch == 0:
                                            $ luszcz_brzuch = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz_speedfight41
                                        else:
                                            if kostka == 8 and luszcz_potylice == 0:
                                                $ luszcz_potylice = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz_speedfight41
                                            else:
                                                jump los_luszcz_speedfight41

        label los_faris_speedfight41:
            if faris_karty == 4:
                jump start_speedfight41
            else:
                $ kostka = renpy.random.randint(1, 8)
                if kostka == 1 and faris_skala == 0:
                    $ faris_skala = 1
                    $ faris_karty += 1
                    jump los_faris_speedfight41
                else:
                    if kostka == 2 and faris_steeeeal == 0:
                        $ faris_steeeeal = 1
                        $ faris_karty += 1
                        jump los_faris_speedfight41
                    else:
                        if kostka == 3 and faris_drill == 0:
                            $ faris_drill = 1
                            $ faris_karty += 1
                            jump los_faris_speedfight41
                        else:
                            if kostka == 4 and faris_rece == 0:
                                $ faris_rece = 1
                                $ faris_karty += 1
                                jump los_faris_speedfight41
                            else:
                                if kostka == 5 and faris_stopy == 0:
                                    $ faris_stopy = 1
                                    $ faris_karty += 1
                                    jump los_faris_speedfight41
                                else:
                                    if kostka == 6 and faris_kolano == 0:
                                        $ faris_kolano = 1
                                        $ faris_karty += 1
                                        jump los_faris_speedfight41
                                    else:
                                        if kostka == 7 and faris_brzuch == 0:
                                            $ faris_brzuch = 1
                                            $ faris_karty += 1
                                            jump los_faris_speedfight41
                                        else:
                                            if kostka == 8 and faris_potylice == 0:
                                                $ faris_potylice = 1
                                                $ faris_karty += 1
                                                jump los_faris_speedfight41
                                            else:
                                                jump los_faris_speedfight41


        
    label start_speedfight41:
        show screen luszcz_karty_screen

        if luszcz_hp_now <= 0:
            hide screen faris_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump przegranko_speedfight41
        
        if faris_shp_now <= 0:
            hide screen faris_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump wygranko_speedfight41
        
        if luszcz_mana + luszcz_zrodelko > 10:
            $ luszcz_mana = 10
        else:
            $ luszcz_mana += luszcz_zrodelko

        if faris_mana + faris_zrodelko > 10:
            $ faris_mana = 10
        else:
            $ faris_mana += faris_zrodelko

        if luszcz_tarcza > 0:
            $ luszcz_tarcza -= 1

        label ruch1_speedfight41:
            menu:
                "{b}Twardy jak Skała (4){/b}" if luszcz_skala == 1:
                    if luszcz_mana < 4:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight41
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz1_speedfight41:
                            if luszcz_karty == 4:
                                $ luszcz_skala = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz1_speedfight41
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz1_speedfight41
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz1_speedfight41
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz1_speedfight41
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz1_speedfight41
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz1_speedfight41
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz1_speedfight41
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz1_speedfight41
                                                            else:
                                                                jump los_luszcz1_speedfight41
                        
                        $ luszcz_tarcza = 3
                        $ luszcz_mana -= 4
                        play sound "audio/sfx/shield.mp3"
                        show l_skala
                        hide screen luszcz_karty_screen
                        "{i}Łuszcz użył umięjetności ”Twardy jak Skała”{/i}"
                        hide l_skala
                        jump end_speedfight41

                "{b}Ręce, które leczą (8){/b}" if luszcz_rece == 1:
                    if luszcz_mana < 8:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight41
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz2_speedfight41:
                            if luszcz_karty == 4:
                                $ luszcz_rece = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz2_speedfight41
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz2_speedfight41
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz2_speedfight41
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz2_speedfight41
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz2_speedfight41
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz2_speedfight41
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz2_speedfight41
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz2_speedfight41
                                                            else:
                                                                jump los_luszcz2_speedfight41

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
                        jump end_speedfight41

                "{b}Steeeeal (3){/b}" if luszcz_steeeeal == 1:
                    if luszcz_mana < 3:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight41
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz3_speedfight41:
                            if luszcz_karty == 4:
                                $ luszcz_steeeeal = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz3_speedfight41
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz3_speedfight41
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz3_speedfight41
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz3_speedfight41
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz3_speedfight41
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz3_speedfight41
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz3_speedfight41
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz3_speedfight41
                                                            else:
                                                                jump los_luszcz3_speedfight41

                        if luszcz_mana + faris_mana // 2 <= 10:
                            $ luszcz_mana = luszcz_mana + faris_mana // 2
                        else:
                            $ luszcz_mana = 10
                        
                        $ faris_mana = faris_mana // 2
                        $ luszcz_mana -= 3
                        play sound "audio/sfx/steal.mp3"
                        show l_steeeeal
                        hide screen luszcz_karty_screen
                        "{i}Łuszcz użył umięjetności ”Steeeeal”{/i}"
                        hide l_steeeeal
                        jump end_speedfight41

                "{b}Drill, baby, drill (10){/b}" if luszcz_drill == 1:
                    if luszcz_mana < 10:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight41
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz4_speedfight41:
                            if luszcz_karty == 4:
                                $ luszcz_drill = 2
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz4_speedfight41
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz4_speedfight41
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz4_speedfight41
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz4_speedfight41
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz4_speedfight41
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz4_speedfight41
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz4_speedfight41
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz4_speedfight41
                                                            else:
                                                                jump los_luszcz4_speedfight41

                        $ luszcz_zrodelko += 1
                        $ luszcz_mana -= 10
                        play sound "audio/sfx/drill.mp3"
                        show l_drill
                        hide screen luszcz_karty_screen
                        "{i}Łuszcz użył umięjetności ”Drill, baby, drill”{/i}"
                        hide l_drill
                        jump end_speedfight41

                "{b}Atak wymierzony w stopy (1){/b}" if luszcz_stopy == 1:
                    if luszcz_mana < 1:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight41
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz5_speedfight41:
                            if luszcz_karty == 4:
                                $ luszcz_stopy = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz5_speedfight41
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz5_speedfight41
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz5_speedfight41
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz5_speedfight41
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz5_speedfight41
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz5_speedfight41
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz5_speedfight41
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz5_speedfight41
                                                            else:
                                                                jump los_luszcz5_speedfight41

                        if faris_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_stopy
                            $ luszcz_mana -= 1
                            "{i}*Łuszcz próbował wykonać atak wymierzony w stopy*{/i}"
                            hide l_stopy
                            jump end_speedfight41

                        if faris_kolano == 1 and faris_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ luszcz_hp_now -= 4

                                $ faris_karty -= 1
                                label los_faris10_speedfight41:
                                    if faris_karty == 4:
                                        $ faris_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and faris_skala == 0:
                                            $ faris_skala = 1
                                            $ faris_karty += 1
                                            jump los_faris10_speedfight41
                                        else:
                                            if kostka == 2 and faris_steeeeal == 0:
                                                $ faris_steeeeal = 1
                                                $ faris_karty += 1
                                                jump los_faris10_speedfight41
                                            else:
                                                if kostka == 3 and faris_drill == 0:
                                                    $ faris_drill = 1
                                                    $ faris_karty += 1
                                                    jump los_faris10_speedfight41
                                                else:
                                                    if kostka == 4 and faris_rece == 0:
                                                        $ faris_rece = 1
                                                        $ faris_karty += 1
                                                        jump los_faris10_speedfight41
                                                    else:
                                                        if kostka == 5 and faris_stopy == 0:
                                                            $ faris_stopy = 1
                                                            $ faris_karty += 1
                                                            jump los_faris10_speedfight41
                                                        else:
                                                            if kostka == 6 and faris_kolano == 0:
                                                                $ faris_kolano = 1
                                                                $ faris_karty += 1
                                                                jump los_faris10_speedfight41
                                                            else:
                                                                if kostka == 7 and faris_brzuch == 0:
                                                                    $ faris_brzuch = 1
                                                                    $ faris_karty += 1
                                                                    jump los_faris10_speedfight41
                                                                else:
                                                                    if kostka == 8 and faris_potylice == 0:
                                                                        $ faris_potylice = 1
                                                                        $ faris_karty += 1
                                                                        jump los_faris10_speedfight41
                                                                    else:
                                                                        jump los_faris10_speedfight41

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ faris_mana -= 3
                                "{i}*Faris NyanNyan kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_stopy
                                hide p_kolano
                                jump end_speedfight41

                        if faris_stopy == 1 and faris_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ faris_karty -= 1
                                label los_faris11_speedfight41:
                                    if faris_karty == 4:
                                        $ faris_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and faris_skala == 0:
                                            $ faris_skala = 1
                                            $ faris_karty += 1
                                            jump los_faris11_speedfight41
                                        else:
                                            if kostka == 2 and faris_steeeeal == 0:
                                                $ faris_steeeeal = 1
                                                $ faris_karty += 1
                                                jump los_faris11_speedfight41
                                            else:
                                                if kostka == 3 and faris_drill == 0:
                                                    $ faris_drill = 1
                                                    $ faris_karty += 1
                                                    jump los_faris11_speedfight41
                                                else:
                                                    if kostka == 4 and faris_rece == 0:
                                                        $ faris_rece = 1
                                                        $ faris_karty += 1
                                                        jump los_faris11_speedfight41
                                                    else:
                                                        if kostka == 5 and faris_stopy == 0:
                                                            $ faris_stopy = 1
                                                            $ faris_karty += 1
                                                            jump los_faris11_speedfight41
                                                        else:
                                                            if kostka == 6 and faris_kolano == 0:
                                                                $ faris_kolano = 1
                                                                $ faris_karty += 1
                                                                jump los_faris11_speedfight41
                                                            else:
                                                                if kostka == 7 and faris_brzuch == 0:
                                                                    $ faris_brzuch = 1
                                                                    $ faris_karty += 1
                                                                    jump los_faris11_speedfight41
                                                                else:
                                                                    if kostka == 8 and faris_potylice == 0:
                                                                        $ faris_potylice = 1
                                                                        $ faris_karty += 1
                                                                        jump los_faris11_speedfight41
                                                                    else:
                                                                        jump los_faris11_speedfight41

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ faris_mana -= 1
                                "{i}*Faris NyanNyan kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_stopy
                                hide p_stopy
                                jump end_speedfight41
                        
                        if faris_brzuch == 1 and faris_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ faris_shp_now -= 1
                                $ faris_karty -= 1
                                label los_faris12_speedfight41:
                                    if faris_karty == 4:
                                        $ faris_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and faris_skala == 0:
                                            $ faris_skala = 1
                                            $ faris_karty += 1
                                            jump los_faris12_speedfight41
                                        else:
                                            if kostka == 2 and faris_steeeeal == 0:
                                                $ faris_steeeeal = 1
                                                $ faris_karty += 1
                                                jump los_faris12_speedfight41
                                            else:
                                                if kostka == 3 and faris_drill == 0:
                                                    $ faris_drill = 1
                                                    $ faris_karty += 1
                                                    jump los_faris12_speedfight41
                                                else:
                                                    if kostka == 4 and faris_rece == 0:
                                                        $ faris_rece = 1
                                                        $ faris_karty += 1
                                                        jump los_faris12_speedfight41
                                                    else:
                                                        if kostka == 5 and faris_stopy == 0:
                                                            $ faris_stopy = 1
                                                            $ faris_karty += 1
                                                            jump los_faris12_speedfight41
                                                        else:
                                                            if kostka == 6 and faris_kolano == 0:
                                                                $ faris_kolano = 1
                                                                $ faris_karty += 1
                                                                jump los_faris12_speedfight41
                                                            else:
                                                                if kostka == 7 and faris_brzuch == 0:
                                                                    $ faris_brzuch = 1
                                                                    $ faris_karty += 1
                                                                    jump los_faris12_speedfight41
                                                                else:
                                                                    if kostka == 8 and faris_potylice == 0:
                                                                        $ faris_potylice = 1
                                                                        $ faris_karty += 1
                                                                        jump los_faris12_speedfight41
                                                                    else:
                                                                        jump los_faris12_speedfight41

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ faris_mana -= 5
                                "{i}*Faris NyanNyan kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_stopy
                                hide p_brzuch
                                jump end_speedfight41
                        
                        if faris_potylice == 1 and faris_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ faris_shp_now -= 11
                                $ faris_karty -= 1
                                label los_faris13_speedfight41:
                                    if faris_karty == 4:
                                        $ faris_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and faris_skala == 0:
                                            $ faris_skala = 1
                                            $ faris_karty += 1
                                            jump los_faris13_speedfight41
                                        else:
                                            if kostka == 2 and faris_steeeeal == 0:
                                                $ faris_steeeeal = 1
                                                $ faris_karty += 1
                                                jump los_faris13_speedfight41
                                            else:
                                                if kostka == 3 and faris_drill == 0:
                                                    $ faris_drill = 1
                                                    $ faris_karty += 1
                                                    jump los_faris13_speedfight41
                                                else:
                                                    if kostka == 4 and faris_rece == 0:
                                                        $ faris_rece = 1
                                                        $ faris_karty += 1
                                                        jump los_faris13_speedfight41
                                                    else:
                                                        if kostka == 5 and faris_stopy == 0:
                                                            $ faris_stopy = 1
                                                            $ faris_karty += 1
                                                            jump los_faris13_speedfight41
                                                        else:
                                                            if kostka == 6 and faris_kolano == 0:
                                                                $ faris_kolano = 1
                                                                $ faris_karty += 1
                                                                jump los_faris13_speedfight41
                                                            else:
                                                                if kostka == 7 and faris_brzuch == 0:
                                                                    $ faris_brzuch = 1
                                                                    $ faris_karty += 1
                                                                    jump los_faris13_speedfight41
                                                                else:
                                                                    if kostka == 8 and faris_potylice == 0:
                                                                        $ faris_potylice = 1
                                                                        $ faris_karty += 1
                                                                        jump los_faris13_speedfight41
                                                                    else:
                                                                        jump los_faris13_speedfight41

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ faris_mana -= 7
                                "{i}*Faris NyanNyan kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_stopy
                                hide p_potylice
                                jump end_speedfight41
                        
                        play sound "audio/sfx/stopy.mp3"
                        hide screen luszcz_karty_screen
                        show l_stopy
                        $ luszcz_mana -= 1
                        $ faris_shp_now -= 1
                        "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"
                        hide l_stopy
                        jump end_speedfight41

                "{b}Atak wymierzony w kolano (3){/b}" if luszcz_kolano == 1:
                    if luszcz_mana < 3:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight41
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz6_speedfight41:
                            if luszcz_karty == 4:
                                $ luszcz_kolano = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz6_speedfight41
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz6_speedfight41
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz6_speedfight41
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz6_speedfight41
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz6_speedfight41
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz6_speedfight41
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz6_speedfight41
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz6_speedfight41
                                                            else:
                                                                jump los_luszcz6_speedfight41

                        if faris_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_kolano
                            $ luszcz_mana -= 3
                            "{i}*Łuszcz próbował wykonać atak wymierzony w kolano*{/i}"
                            hide l_kolano
                            jump end_speedfight41

                        if faris_brzuch == 1 and faris_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ luszcz_hp_now -= 7
                                $ faris_karty -= 1
                                label los_faris14_speedfight41:
                                    if faris_karty == 4:
                                        $ faris_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and faris_skala == 0:
                                            $ faris_skala = 1
                                            $ faris_karty += 1
                                            jump los_faris14_speedfight41
                                        else:
                                            if kostka == 2 and faris_steeeeal == 0:
                                                $ faris_steeeeal = 1
                                                $ faris_karty += 1
                                                jump los_faris14_speedfight41
                                            else:
                                                if kostka == 3 and faris_drill == 0:
                                                    $ faris_drill = 1
                                                    $ faris_karty += 1
                                                    jump los_faris14_speedfight41
                                                else:
                                                    if kostka == 4 and faris_rece == 0:
                                                        $ faris_rece = 1
                                                        $ faris_karty += 1
                                                        jump los_faris14_speedfight41
                                                    else:
                                                        if kostka == 5 and faris_stopy == 0:
                                                            $ faris_stopy = 1
                                                            $ faris_karty += 1
                                                            jump los_faris14_speedfight41
                                                        else:
                                                            if kostka == 6 and faris_kolano == 0:
                                                                $ faris_kolano = 1
                                                                $ faris_karty += 1
                                                                jump los_faris14_speedfight41
                                                            else:
                                                                if kostka == 7 and faris_brzuch == 0:
                                                                    $ faris_brzuch = 1
                                                                    $ faris_karty += 1
                                                                    jump los_faris14_speedfight41
                                                                else:
                                                                    if kostka == 8 and faris_potylice == 0:
                                                                        $ faris_potylice = 1
                                                                        $ faris_karty += 1
                                                                        jump los_faris14_speedfight41
                                                                    else:
                                                                        jump los_faris14_speedfight41

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ faris_mana -= 5
                                "{i}*Faris NyanNyan kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_kolano
                                hide p_brzuch
                                jump end_speedfight41
                        
                        if faris_kolano == 1 and faris_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ faris_karty -= 1
                                label los_faris15_speedfight41:
                                    if faris_karty == 4:
                                        $ faris_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and faris_skala == 0:
                                            $ faris_skala = 1
                                            $ faris_karty += 1
                                            jump los_faris15_speedfight41
                                        else:
                                            if kostka == 2 and faris_steeeeal == 0:
                                                $ faris_steeeeal = 1
                                                $ faris_karty += 1
                                                jump los_faris15_speedfight41
                                            else:
                                                if kostka == 3 and faris_drill == 0:
                                                    $ faris_drill = 1
                                                    $ faris_karty += 1
                                                    jump los_faris15_speedfight41
                                                else:
                                                    if kostka == 4 and faris_rece == 0:
                                                        $ faris_rece = 1
                                                        $ faris_karty += 1
                                                        jump los_faris15_speedfight41
                                                    else:
                                                        if kostka == 5 and faris_stopy == 0:
                                                            $ faris_stopy = 1
                                                            $ faris_karty += 1
                                                            jump los_faris15_speedfight41
                                                        else:
                                                            if kostka == 6 and faris_kolano == 0:
                                                                $ faris_kolano = 1
                                                                $ faris_karty += 1
                                                                jump los_faris15_speedfight41
                                                            else:
                                                                if kostka == 7 and faris_brzuch == 0:
                                                                    $ faris_brzuch = 1
                                                                    $ faris_karty += 1
                                                                    jump los_faris15_speedfight41
                                                                else:
                                                                    if kostka == 8 and faris_potylice == 0:
                                                                        $ faris_potylice = 1
                                                                        $ faris_karty += 1
                                                                        jump los_faris15_speedfight41
                                                                    else:
                                                                        jump los_faris15_speedfight41

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ faris_mana -= 3
                                "{i}*Faris NyanNyan kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_kolano
                                hide p_kolano
                                jump end_speedfight41
                        
                        if faris_potylice == 1 and faris_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ faris_shp_now -= 4
                                $ faris_karty -= 1
                                label los_faris16_speedfight41:
                                    if faris_karty == 4:
                                        $ faris_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and faris_skala == 0:
                                            $ faris_skala = 1
                                            $ faris_karty += 1
                                            jump los_faris16_speedfight41
                                        else:
                                            if kostka == 2 and faris_steeeeal == 0:
                                                $ faris_steeeeal = 1
                                                $ faris_karty += 1
                                                jump los_faris16_speedfight41
                                            else:
                                                if kostka == 3 and faris_drill == 0:
                                                    $ faris_drill = 1
                                                    $ faris_karty += 1
                                                    jump los_faris16_speedfight41
                                                else:
                                                    if kostka == 4 and faris_rece == 0:
                                                        $ faris_rece = 1
                                                        $ faris_karty += 1
                                                        jump los_faris16_speedfight41
                                                    else:
                                                        if kostka == 5 and faris_stopy == 0:
                                                            $ faris_stopy = 1
                                                            $ faris_karty += 1
                                                            jump los_faris16_speedfight41
                                                        else:
                                                            if kostka == 6 and faris_kolano == 0:
                                                                $ faris_kolano = 1
                                                                $ faris_karty += 1
                                                                jump los_faris16_speedfight41
                                                            else:
                                                                if kostka == 7 and faris_brzuch == 0:
                                                                    $ faris_brzuch = 1
                                                                    $ faris_karty += 1
                                                                    jump los_faris16_speedfight41
                                                                else:
                                                                    if kostka == 8 and faris_potylice == 0:
                                                                        $ faris_potylice = 1
                                                                        $ faris_karty += 1
                                                                        jump los_faris16_speedfight41
                                                                    else:
                                                                        jump los_faris16_speedfight41

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ faris_mana -= 7
                                "{i}*Faris NyanNyan kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_kolano
                                hide p_potylice
                                jump end_speedfight41
                        
                        if faris_stopy == 1 and faris_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ faris_shp_now -= 5
                                $ faris_karty -= 1
                                label los_faris17_speedfight41:
                                    if faris_karty == 4:
                                        $ faris_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and faris_skala == 0:
                                            $ faris_skala = 1
                                            $ faris_karty += 1
                                            jump los_faris17_speedfight41
                                        else:
                                            if kostka == 2 and faris_steeeeal == 0:
                                                $ faris_steeeeal = 1
                                                $ faris_karty += 1
                                                jump los_faris17_speedfight41
                                            else:
                                                if kostka == 3 and faris_drill == 0:
                                                    $ faris_drill = 1
                                                    $ faris_karty += 1
                                                    jump los_faris17_speedfight41
                                                else:
                                                    if kostka == 4 and faris_rece == 0:
                                                        $ faris_rece = 1
                                                        $ faris_karty += 1
                                                        jump los_faris17_speedfight41
                                                    else:
                                                        if kostka == 5 and faris_stopy == 0:
                                                            $ faris_stopy = 1
                                                            $ faris_karty += 1
                                                            jump los_faris17_speedfight41
                                                        else:
                                                            if kostka == 6 and faris_kolano == 0:
                                                                $ faris_kolano = 1
                                                                $ faris_karty += 1
                                                                jump los_faris17_speedfight41
                                                            else:
                                                                if kostka == 7 and faris_brzuch == 0:
                                                                    $ faris_brzuch = 1
                                                                    $ faris_karty += 1
                                                                    jump los_faris17_speedfight41
                                                                else:
                                                                    if kostka == 8 and faris_potylice == 0:
                                                                        $ faris_potylice = 1
                                                                        $ faris_karty += 1
                                                                        jump los_faris17_speedfight41
                                                                    else:
                                                                        jump los_faris17_speedfight41

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ faris_mana -= 1
                                "{i}*Faris NyanNyan kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_kolano
                                hide p_stopy
                                jump end_speedfight41
                        
                        play sound "audio/sfx/kolano.mp3"
                        hide screen luszcz_karty_screen
                        show l_kolano
                        $ luszcz_mana -= 3
                        $ faris_shp_now -= 4
                        "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"
                        hide l_kolano
                        jump end_speedfight41

                "{b}Atak wymierzony w brzuch (5){/b}" if luszcz_brzuch == 1:
                    if luszcz_mana < 5:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight41
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz7_speedfight41:
                            if luszcz_karty == 4:
                                $ luszcz_brzuch = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz7_speedfight41
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz7_speedfight41
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz7_speedfight41
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz7_speedfight41
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz7_speedfight41
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz7_speedfight41
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz7_speedfight41
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz7_speedfight41
                                                            else:
                                                                jump los_luszcz7_speedfight41

                        if faris_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_brzuch
                            $ luszcz_mana -= 5
                            "{i}*Łuszcz próbował wykonać atak wymierzony w brzuch*{/i}"
                            hide l_brzuch
                            jump end_speedfight41

                        if faris_potylice == 1 and faris_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ luszcz_hp_now -= 10
                                $ faris_karty -= 1
                                label los_faris18_speedfight41:
                                    if faris_karty == 4:
                                        $ faris_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and faris_skala == 0:
                                            $ faris_skala = 1
                                            $ faris_karty += 1
                                            jump los_faris18_speedfight41
                                        else:
                                            if kostka == 2 and faris_steeeeal == 0:
                                                $ faris_steeeeal = 1
                                                $ faris_karty += 1
                                                jump los_faris18_speedfight41
                                            else:
                                                if kostka == 3 and faris_drill == 0:
                                                    $ faris_drill = 1
                                                    $ faris_karty += 1
                                                    jump los_faris18_speedfight41
                                                else:
                                                    if kostka == 4 and faris_rece == 0:
                                                        $ faris_rece = 1
                                                        $ faris_karty += 1
                                                        jump los_faris18_speedfight41
                                                    else:
                                                        if kostka == 5 and faris_stopy == 0:
                                                            $ faris_stopy = 1
                                                            $ faris_karty += 1
                                                            jump los_faris18_speedfight41
                                                        else:
                                                            if kostka == 6 and faris_kolano == 0:
                                                                $ faris_kolano = 1
                                                                $ faris_karty += 1
                                                                jump los_faris18_speedfight41
                                                            else:
                                                                if kostka == 7 and faris_brzuch == 0:
                                                                    $ faris_brzuch = 1
                                                                    $ faris_karty += 1
                                                                    jump los_faris18_speedfight41
                                                                else:
                                                                    if kostka == 8 and faris_potylice == 0:
                                                                        $ faris_potylice = 1
                                                                        $ faris_karty += 1
                                                                        jump los_faris18_speedfight41
                                                                    else:
                                                                        jump los_faris18_speedfight41

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ faris_mana -= 7
                                "{i}*Faris NyanNyan kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_brzuch
                                hide p_potylice
                                jump end_speedfight41

                        if faris_brzuch == 1 and faris_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ faris_karty -= 1
                                label los_faris19_speedfight41:
                                    if faris_karty == 4:
                                        $ faris_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and faris_skala == 0:
                                            $ faris_skala = 1
                                            $ faris_karty += 1
                                            jump los_faris19_speedfight41
                                        else:
                                            if kostka == 2 and faris_steeeeal == 0:
                                                $ faris_steeeeal = 1
                                                $ faris_karty += 1
                                                jump los_faris19_speedfight41
                                            else:
                                                if kostka == 3 and faris_drill == 0:
                                                    $ faris_drill = 1
                                                    $ faris_karty += 1
                                                    jump los_faris19_speedfight41
                                                else:
                                                    if kostka == 4 and faris_rece == 0:
                                                        $ faris_rece = 1
                                                        $ faris_karty += 1
                                                        jump los_faris19_speedfight41
                                                    else:
                                                        if kostka == 5 and faris_stopy == 0:
                                                            $ faris_stopy = 1
                                                            $ faris_karty += 1
                                                            jump los_faris19_speedfight41
                                                        else:
                                                            if kostka == 6 and faris_kolano == 0:
                                                                $ faris_kolano = 1
                                                                $ faris_karty += 1
                                                                jump los_faris19_speedfight41
                                                            else:
                                                                if kostka == 7 and faris_brzuch == 0:
                                                                    $ faris_brzuch = 1
                                                                    $ faris_karty += 1
                                                                    jump los_faris19_speedfight41
                                                                else:
                                                                    if kostka == 8 and faris_potylice == 0:
                                                                        $ faris_potylice = 1
                                                                        $ faris_karty += 1
                                                                        jump los_faris19_speedfight41
                                                                    else:
                                                                        jump los_faris19_speedfight41

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ faris_mana -= 5
                                "{i}*Faris NyanNyan kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_brzuch
                                hide p_brzuch
                                jump end_speedfight41
                        
                        if faris_stopy == 1 and faris_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ faris_shp_now -= 7
                                $ faris_karty -= 1
                                label los_faris20_speedfight41:
                                    if faris_karty == 4:
                                        $ faris_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and faris_skala == 0:
                                            $ faris_skala = 1
                                            $ faris_karty += 1
                                            jump los_faris20_speedfight41
                                        else:
                                            if kostka == 2 and faris_steeeeal == 0:
                                                $ faris_steeeeal = 1
                                                $ faris_karty += 1
                                                jump los_faris20_speedfight41
                                            else:
                                                if kostka == 3 and faris_drill == 0:
                                                    $ faris_drill = 1
                                                    $ faris_karty += 1
                                                    jump los_faris20_speedfight41
                                                else:
                                                    if kostka == 4 and faris_rece == 0:
                                                        $ faris_rece = 1
                                                        $ faris_karty += 1
                                                        jump los_faris20_speedfight41
                                                    else:
                                                        if kostka == 5 and faris_stopy == 0:
                                                            $ faris_stopy = 1
                                                            $ faris_karty += 1
                                                            jump los_faris20_speedfight41
                                                        else:
                                                            if kostka == 6 and faris_kolano == 0:
                                                                $ faris_kolano = 1
                                                                $ faris_karty += 1
                                                                jump los_faris20_speedfight41
                                                            else:
                                                                if kostka == 7 and faris_brzuch == 0:
                                                                    $ faris_brzuch = 1
                                                                    $ faris_karty += 1
                                                                    jump los_faris20_speedfight41
                                                                else:
                                                                    if kostka == 8 and faris_potylice == 0:
                                                                        $ faris_potylice = 1
                                                                        $ faris_karty += 1
                                                                        jump los_faris20_speedfight41
                                                                    else:
                                                                        jump los_faris20_speedfight41

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ faris_mana -= 1
                                "{i}*Faris NyanNyan kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_brzuch
                                hide p_stopy
                                jump end_speedfight41
                        
                        if faris_kolano == 1 and faris_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ faris_shp_now -= 11
                                $ faris_karty -= 1
                                label los_faris21_speedfight41:
                                    if faris_karty == 4:
                                        $ faris_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and faris_skala == 0:
                                            $ faris_skala = 1
                                            $ faris_karty += 1
                                            jump los_faris21_speedfight41
                                        else:
                                            if kostka == 2 and faris_steeeeal == 0:
                                                $ faris_steeeeal = 1
                                                $ faris_karty += 1
                                                jump los_faris21_speedfight41
                                            else:
                                                if kostka == 3 and faris_drill == 0:
                                                    $ faris_drill = 1
                                                    $ faris_karty += 1
                                                    jump los_faris21_speedfight41
                                                else:
                                                    if kostka == 4 and faris_rece == 0:
                                                        $ faris_rece = 1
                                                        $ faris_karty += 1
                                                        jump los_faris21_speedfight41
                                                    else:
                                                        if kostka == 5 and faris_stopy == 0:
                                                            $ faris_stopy = 1
                                                            $ faris_karty += 1
                                                            jump los_faris21_speedfight41
                                                        else:
                                                            if kostka == 6 and faris_kolano == 0:
                                                                $ faris_kolano = 1
                                                                $ faris_karty += 1
                                                                jump los_faris21_speedfight41
                                                            else:
                                                                if kostka == 7 and faris_brzuch == 0:
                                                                    $ faris_brzuch = 1
                                                                    $ faris_karty += 1
                                                                    jump los_faris21_speedfight41
                                                                else:
                                                                    if kostka == 8 and faris_potylice == 0:
                                                                        $ faris_potylice = 1
                                                                        $ faris_karty += 1
                                                                        jump los_faris21_speedfight41
                                                                    else:
                                                                        jump los_faris21_speedfight41

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ faris_mana -= 3
                                "{i}*Faris NyanNyan kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_brzuch
                                hide p_kolano
                                jump end_speedfight41
                        
                        play sound "audio/sfx/brzuch.mp3"
                        hide screen luszcz_karty_screen
                        show l_brzuch
                        $ luszcz_mana -= 5
                        $ faris_shp_now -= 7
                        "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"
                        hide l_brzuch
                        jump end_speedfight41

                "{b}Atak wymierzony w potylicę (7){/b}" if luszcz_potylice == 1:
                    if luszcz_mana < 7:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight41
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz8_speedfight41:
                            if luszcz_karty == 4:
                                $ luszcz_potylice = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz8_speedfight41
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz8_speedfight41
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz8_speedfight41
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz8_speedfight41
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz8_speedfight41
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz8_speedfight41
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz8_speedfight41
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz8_speedfight41
                                                            else:
                                                                jump los_luszcz8_speedfight41
                        
                        if faris_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_potylice
                            $ luszcz_mana -= 7
                            "{i}*Łuszcz próbował wykonać atak wymierzony w potylicę*{/i}"
                            hide l_potylice
                            jump end_speedfight41

                        if faris_stopy == 1 and faris_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ luszcz_hp_now -= 1
                                $ faris_karty -= 1
                                label los_faris22_speedfight41:
                                    if faris_karty == 4:
                                        $ faris_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and faris_skala == 0:
                                            $ faris_skala = 1
                                            $ faris_karty += 1
                                            jump los_faris22_speedfight41
                                        else:
                                            if kostka == 2 and faris_steeeeal == 0:
                                                $ faris_steeeeal = 1
                                                $ faris_karty += 1
                                                jump los_faris22_speedfight41
                                            else:
                                                if kostka == 3 and faris_drill == 0:
                                                    $ faris_drill = 1
                                                    $ faris_karty += 1
                                                    jump los_faris22_speedfight41
                                                else:
                                                    if kostka == 4 and faris_rece == 0:
                                                        $ faris_rece = 1
                                                        $ faris_karty += 1
                                                        jump los_faris22_speedfight41
                                                    else:
                                                        if kostka == 5 and faris_stopy == 0:
                                                            $ faris_stopy = 1
                                                            $ faris_karty += 1
                                                            jump los_faris22_speedfight41
                                                        else:
                                                            if kostka == 6 and faris_kolano == 0:
                                                                $ faris_kolano = 1
                                                                $ faris_karty += 1
                                                                jump los_faris22_speedfight41
                                                            else:
                                                                if kostka == 7 and faris_brzuch == 0:
                                                                    $ faris_brzuch = 1
                                                                    $ faris_karty += 1
                                                                    jump los_faris22_speedfight41
                                                                else:
                                                                    if kostka == 8 and faris_potylice == 0:
                                                                        $ faris_potylice = 1
                                                                        $ faris_karty += 1
                                                                        jump los_faris22_speedfight41
                                                                    else:
                                                                        jump los_faris22_speedfight41

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ faris_mana -= 1
                                "{i}*Faris NyanNyan kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_potylice
                                hide p_stopy
                                jump end_speedfight41
                        
                        if faris_potylice == 1 and faris_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ faris_karty -= 1
                                label los_faris23_speedfight41:
                                    if faris_karty == 4:
                                        $ faris_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and faris_skala == 0:
                                            $ faris_skala = 1
                                            $ faris_karty += 1
                                            jump los_faris23_speedfight41
                                        else:
                                            if kostka == 2 and faris_steeeeal == 0:
                                                $ faris_steeeeal = 1
                                                $ faris_karty += 1
                                                jump los_faris23_speedfight41
                                            else:
                                                if kostka == 3 and faris_drill == 0:
                                                    $ faris_drill = 1
                                                    $ faris_karty += 1
                                                    jump los_faris23_speedfight41
                                                else:
                                                    if kostka == 4 and faris_rece == 0:
                                                        $ faris_rece = 1
                                                        $ faris_karty += 1
                                                        jump los_faris23_speedfight41
                                                    else:
                                                        if kostka == 5 and faris_stopy == 0:
                                                            $ faris_stopy = 1
                                                            $ faris_karty += 1
                                                            jump los_faris23_speedfight41
                                                        else:
                                                            if kostka == 6 and faris_kolano == 0:
                                                                $ faris_kolano = 1
                                                                $ faris_karty += 1
                                                                jump los_faris23_speedfight41
                                                            else:
                                                                if kostka == 7 and faris_brzuch == 0:
                                                                    $ faris_brzuch = 1
                                                                    $ faris_karty += 1
                                                                    jump los_faris23_speedfight41
                                                                else:
                                                                    if kostka == 8 and faris_potylice == 0:
                                                                        $ faris_potylice = 1
                                                                        $ faris_karty += 1
                                                                        jump los_faris23_speedfight41
                                                                    else:
                                                                        jump los_faris23_speedfight41

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ faris_mana -= 1
                                "{i}*Faris NyanNyan kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_potylice
                                hide p_potylice
                                jump end_speedfight41
                        
                        if faris_kolano == 1 and faris_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ faris_shp_now -= 10
                                $ faris_karty -= 1
                                label los_faris24_speedfight41:
                                    if faris_karty == 4:
                                        $ faris_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and faris_skala == 0:
                                            $ faris_skala = 1
                                            $ faris_karty += 1
                                            jump los_faris24_speedfight41
                                        else:
                                            if kostka == 2 and faris_steeeeal == 0:
                                                $ faris_steeeeal = 1
                                                $ faris_karty += 1
                                                jump los_faris24_speedfight41
                                            else:
                                                if kostka == 3 and faris_drill == 0:
                                                    $ faris_drill = 1
                                                    $ faris_karty += 1
                                                    jump los_faris24_speedfight41
                                                else:
                                                    if kostka == 4 and faris_rece == 0:
                                                        $ faris_rece = 1
                                                        $ faris_karty += 1
                                                        jump los_faris24_speedfight41
                                                    else:
                                                        if kostka == 5 and faris_stopy == 0:
                                                            $ faris_stopy = 1
                                                            $ faris_karty += 1
                                                            jump los_faris24_speedfight41
                                                        else:
                                                            if kostka == 6 and faris_kolano == 0:
                                                                $ faris_kolano = 1
                                                                $ faris_karty += 1
                                                                jump los_faris24_speedfight41
                                                            else:
                                                                if kostka == 7 and faris_brzuch == 0:
                                                                    $ faris_brzuch = 1
                                                                    $ faris_karty += 1
                                                                    jump los_faris24_speedfight41
                                                                else:
                                                                    if kostka == 8 and faris_potylice == 0:
                                                                        $ faris_potylice = 1
                                                                        $ faris_karty += 1
                                                                        jump los_faris24_speedfight41
                                                                    else:
                                                                        jump los_faris24_speedfight41

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ faris_mana -= 3
                                "{i}*Faris NyanNyan kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_potylice
                                hide p_kolano
                                jump end_speedfight41
                        
                        if faris_brzuch == 1 and faris_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ faris_shp_now -= 17
                                $ faris_karty -= 1
                                label los_faris25_speedfight41:
                                    if faris_karty == 4:
                                        $ faris_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and faris_skala == 0:
                                            $ faris_skala = 1
                                            $ faris_karty += 1
                                            jump los_faris25_speedfight41
                                        else:
                                            if kostka == 2 and faris_steeeeal == 0:
                                                $ faris_steeeeal = 1
                                                $ faris_karty += 1
                                                jump los_faris25_speedfight41
                                            else:
                                                if kostka == 3 and faris_drill == 0:
                                                    $ faris_drill = 1
                                                    $ faris_karty += 1
                                                    jump los_faris25_speedfight41
                                                else:
                                                    if kostka == 4 and faris_rece == 0:
                                                        $ faris_rece = 1
                                                        $ faris_karty += 1
                                                        jump los_faris25_speedfight41
                                                    else:
                                                        if kostka == 5 and faris_stopy == 0:
                                                            $ faris_stopy = 1
                                                            $ faris_karty += 1
                                                            jump los_faris25_speedfight41
                                                        else:
                                                            if kostka == 6 and faris_kolano == 0:
                                                                $ faris_kolano = 1
                                                                $ faris_karty += 1
                                                                jump los_faris25_speedfight41
                                                            else:
                                                                if kostka == 7 and faris_brzuch == 0:
                                                                    $ faris_brzuch = 1
                                                                    $ faris_karty += 1
                                                                    jump los_faris25_speedfight41
                                                                else:
                                                                    if kostka == 8 and faris_potylice == 0:
                                                                        $ faris_potylice = 1
                                                                        $ faris_karty += 1
                                                                        jump los_faris25_speedfight41
                                                                    else:
                                                                        jump los_faris25_speedfight41

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ faris_mana -= 5
                                "{i}*Faris NyanNyan kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_potylice
                                hide p_brzuch
                                jump end_speedfight41
                        
                        play sound "audio/sfx/potylice.mp3"
                        hide screen luszcz_karty_screen
                        show l_potylice
                        $ luszcz_mana -= 7
                        $ faris_shp_now -= 10
                        "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"
                        hide l_potylice
                        jump end_speedfight41

                "{b}Czekaj{/b}":
                    hide screen luszcz_karty_screen
                    jump end_speedfight41

    label end_speedfight41:
        if luszcz_hp_now <= 0:
            hide screen faris_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump przegranko_speedfight41
        
        if faris_shp_now <= 0:
            hide screen faris_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump wygranko_speedfight41
        
        if faris_tarcza > 0:
            $ faris_tarcza -= 1
        
        label ruch2_speedfight41:
            if faris_drill == 1 and faris_mana == 10:
                $ faris_karty -= 1
                label los_faris1_speedfight41:
                    if faris_karty == 4:
                        $ faris_drill = 2
                    else:
                        $ kostka = renpy.random.randint(1, 8)
                        if kostka == 1 and faris_skala == 0:
                            $ faris_skala = 1
                            $ faris_karty += 1
                            jump los_faris1_speedfight41
                        else:
                            if kostka == 2 and faris_steeeeal == 0:
                                $ faris_steeeeal = 1
                                $ faris_karty += 1
                                jump los_faris1_speedfight41
                            else:
                                if kostka == 3 and faris_drill == 0:
                                    $ faris_drill = 1
                                    $ faris_karty += 1
                                    jump los_faris1_speedfight41
                                else:
                                    if kostka == 4 and faris_rece == 0:
                                        $ faris_rece = 1
                                        $ faris_karty += 1
                                        jump los_faris1_speedfight41
                                    else:
                                        if kostka == 5 and faris_stopy == 0:
                                            $ faris_stopy = 1
                                            $ faris_karty += 1
                                            jump los_faris1_speedfight41
                                        else:
                                            if kostka == 6 and faris_kolano == 0:
                                                $ faris_kolano = 1
                                                $ faris_karty += 1
                                                jump los_faris1_speedfight41
                                            else:
                                                if kostka == 7 and faris_brzuch == 0:
                                                    $ faris_brzuch = 1
                                                    $ faris_karty += 1
                                                    jump los_faris1_speedfight41
                                                else:
                                                    if kostka == 8 and faris_potylice == 0:
                                                        $ faris_potylice = 1
                                                        $ faris_karty += 1
                                                        jump los_faris1_speedfight41
                                                    else:
                                                        jump los_faris1_speedfight41
                $ faris_zrodelko += 1
                $ faris_mana -= 10
                play sound "audio/sfx/drill.mp3"
                show p_drill
                "{i}*Faris NyanNyan użyła umięjetności ”Drill, baby, drill”*{/i}"
                hide p_drill
                jump start_speedfight41

            if faris_potylice == 1 and faris_mana >= 7:
                if faris_mana == 10:
                    $ faris_karty -= 1
                    label los_faris67_speedfight41:
                        if faris_karty == 4:
                            $ faris_potylice = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and faris_skala == 0:
                                $ faris_skala = 1
                                $ faris_karty += 1
                                jump los_faris67_speedfight41
                            else:
                                if kostka == 2 and faris_steeeeal == 0:
                                    $ faris_steeeeal = 1
                                    $ faris_karty += 1
                                    jump los_faris67_speedfight41
                                else:
                                    if kostka == 3 and faris_drill == 0:
                                        $ faris_drill = 1
                                        $ faris_karty += 1
                                        jump los_faris67_speedfight41
                                    else:
                                        if kostka == 4 and faris_rece == 0:
                                            $ faris_rece = 1
                                            $ faris_karty += 1
                                            jump los_faris67_speedfight41
                                        else:
                                            if kostka == 5 and faris_stopy == 0:
                                                $ faris_stopy = 1
                                                $ faris_karty += 1
                                                jump los_faris67_speedfight41
                                            else:
                                                if kostka == 6 and faris_kolano == 0:
                                                    $ faris_kolano = 1
                                                    $ faris_karty += 1
                                                    jump los_faris67_speedfight41
                                                else:
                                                    if kostka == 7 and faris_brzuch == 0:
                                                        $ faris_brzuch = 1
                                                        $ faris_karty += 1
                                                        jump los_faris67_speedfight41
                                                    else:
                                                        if kostka == 8 and faris_potylice == 0:
                                                            $ faris_potylice = 1
                                                            $ faris_karty += 1
                                                            jump los_faris67_speedfight41
                                                        else:
                                                            jump los_faris67_speedfight41

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_potylice
                        $ faris_mana -= 7
                        "{i}*Faris NyanNyan próbowała wykonać atak wymierzony w potylicę*{/i}"
                        hide p_potylice
                        jump start_speedfight41

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/potylice.mp3"
                        show p_potylice
                        $ faris_mana -= 7
                        $ luszcz_hp_now -= 10
                        "{i}*Faris NyanNyan wykonuje atak wymierzony w potylicę*{/i}"
                        hide p_potylice

                        jump start_speedfight41
                    else:
                        play sound "audio/sfx/potylice.mp3"
                        show p_potylice
                        $ faris_mana -= 7
                        "{i}*Faris NyanNyan wykonuje atak wymierzony w potylicę*{/i}"
                        show screen luszcz_karty_screen
                        label potylice1_speedfight41:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight41
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz85_speedfight41:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz85_speedfight41
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz85_speedfight41
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz85_speedfight41
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz85_speedfight41
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz85_speedfight41
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz85_speedfight41
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz85_speedfight41
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz85_speedfight41
                                                                            else:
                                                                                jump los_luszcz85_speedfight41

                                        $ faris_shp_now -= 1

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_potylice
                                        jump start_speedfight41
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight41
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz86_speedfight41:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz86_speedfight41
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz86_speedfight41
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz86_speedfight41
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz86_speedfight41
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz86_speedfight41
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz86_speedfight41
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz86_speedfight41
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz86_speedfight41
                                                                            else:
                                                                                jump los_luszcz86_speedfight41

                                        $ luszcz_hp_now -= 10

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_potylice
                                        jump start_speedfight41

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight41
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz87_speedfight41:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz87_speedfight41
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz87_speedfight41
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz87_speedfight41
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz87_speedfight41
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz87_speedfight41
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz87_speedfight41
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz87_speedfight41
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz87_speedfight41
                                                                            else:
                                                                                jump los_luszcz87_speedfight41

                                        $ luszcz_hp_now -= 17
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_potylice
                                        jump start_speedfight41
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight41
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz88_speedfight41:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz88_speedfight41
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz88_speedfight41
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz88_speedfight41
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz88_speedfight41
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz88_speedfight41
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz88_speedfight41
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz88_speedfight41
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz88_speedfight41
                                                                            else:
                                                                                jump los_luszcz88_speedfight41
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_potylice
                                        jump start_speedfight41

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/potylice.mp3"
                                    $ luszcz_hp_now -= 10
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_potylice

                                    jump start_speedfight41
                
                else:
                    if faris_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if faris_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ faris_karty -= 1
                        label los_faris68_speedfight41:
                            if faris_karty == 4:
                                $ faris_potylice = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and faris_skala == 0:
                                    $ faris_skala = 1
                                    $ faris_karty += 1
                                    jump los_faris68_speedfight41
                                else:
                                    if kostka == 2 and faris_steeeeal == 0:
                                        $ faris_steeeeal = 1
                                        $ faris_karty += 1
                                        jump los_faris68_speedfight41
                                    else:
                                        if kostka == 3 and faris_drill == 0:
                                            $ faris_drill = 1
                                            $ faris_karty += 1
                                            jump los_faris68_speedfight41
                                        else:
                                            if kostka == 4 and faris_rece == 0:
                                                $ faris_rece = 1
                                                $ faris_karty += 1
                                                jump los_faris68_speedfight41
                                            else:
                                                if kostka == 5 and faris_stopy == 0:
                                                    $ faris_stopy = 1
                                                    $ faris_karty += 1
                                                    jump los_faris68_speedfight41
                                                else:
                                                    if kostka == 6 and faris_kolano == 0:
                                                        $ faris_kolano = 1
                                                        $ faris_karty += 1
                                                        jump los_faris68_speedfight41
                                                    else:
                                                        if kostka == 7 and faris_brzuch == 0:
                                                            $ faris_brzuch = 1
                                                            $ faris_karty += 1
                                                            jump los_faris68_speedfight41
                                                        else:
                                                            if kostka == 8 and faris_potylice == 0:
                                                                $ faris_potylice = 1
                                                                $ faris_karty += 1
                                                                jump los_faris68_speedfight41
                                                            else:
                                                                jump los_faris68_speedfight41

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_potylice
                            $ faris_mana -= 7
                            "{i}*Faris NyanNyan próbowała wykonać atak wymierzony w potylicę*{/i}"
                            hide p_potylice
                            jump start_speedfight41

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/potylice.mp3"
                            show p_potylice
                            $ faris_mana -= 7
                            $ luszcz_hp_now -= 10
                            "{i}*Faris NyanNyan wykonuje atak wymierzony w potylicę*{/i}"
                            hide p_potylice

                            jump start_speedfight41
                        else:
                            play sound "audio/sfx/potylice.mp3"
                            show p_potylice
                            $ faris_mana -= 7
                            "{i}*Faris NyanNyan wykonuje atak wymierzony w potylicę*{/i}"
                            show screen luszcz_karty_screen
                            label potylice2_speedfight41:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight41
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz95_speedfight41:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz95_speedfight41
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz95_speedfight41
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz95_speedfight41
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz95_speedfight41
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz95_speedfight41
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz95_speedfight41
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz95_speedfight41
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz95_speedfight41
                                                                                else:
                                                                                    jump los_luszcz95_speedfight41

                                            $ faris_shp_now -= 1

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_potylice
                                            jump start_speedfight41
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight41
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz96_speedfight41:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz96_speedfight41
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz96_speedfight41
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz96_speedfight41
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz96_speedfight41
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz96_speedfight41
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz96_speedfight41
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz96_speedfight41
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz96_speedfight41
                                                                                else:
                                                                                    jump los_luszcz96_speedfight41

                                            $ luszcz_hp_now -= 10

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_potylice
                                            jump start_speedfight41

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight41
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz97_speedfight41:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz97_speedfight41
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz97_speedfight41
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz97_speedfight41
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz97_speedfight41
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz97_speedfight41
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz97_speedfight41
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz97_speedfight41
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz97_speedfight41
                                                                                else:
                                                                                    jump los_luszcz97_speedfight41

                                            $ luszcz_hp_now -= 17
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_potylice
                                            jump start_speedfight41
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight41
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz98_speedfight41:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz98_speedfight41
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz98_speedfight41
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz98_speedfight41
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz98_speedfight41
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz98_speedfight41
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz98_speedfight41
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz98_speedfight41
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz98_speedfight41
                                                                                else:
                                                                                    jump los_luszcz98_speedfight41
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_potylice
                                            jump start_speedfight41

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/potylice.mp3"
                                        $ luszcz_hp_now -= 10
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_potylice

                                        jump start_speedfight41

            if faris_brzuch == 1 and faris_mana >= 5:
                if faris_mana == 10:
                    $ faris_karty -= 1
                    label los_faris31_speedfight41:
                        if faris_karty == 4:
                            $ faris_brzuch = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and faris_skala == 0:
                                $ faris_skala = 1
                                $ faris_karty += 1
                                jump los_faris31_speedfight41
                            else:
                                if kostka == 2 and faris_steeeeal == 0:
                                    $ faris_steeeeal = 1
                                    $ faris_karty += 1
                                    jump los_faris31_speedfight41
                                else:
                                    if kostka == 3 and faris_drill == 0:
                                        $ faris_drill = 1
                                        $ faris_karty += 1
                                        jump los_faris31_speedfight41
                                    else:
                                        if kostka == 4 and faris_rece == 0:
                                            $ faris_rece = 1
                                            $ faris_karty += 1
                                            jump los_faris31_speedfight41
                                        else:
                                            if kostka == 5 and faris_stopy == 0:
                                                $ faris_stopy = 1
                                                $ faris_karty += 1
                                                jump los_faris31_speedfight41
                                            else:
                                                if kostka == 6 and faris_kolano == 0:
                                                    $ faris_kolano = 1
                                                    $ faris_karty += 1
                                                    jump los_faris31_speedfight41
                                                else:
                                                    if kostka == 7 and faris_brzuch == 0:
                                                        $ faris_brzuch = 1
                                                        $ faris_karty += 1
                                                        jump los_faris31_speedfight41
                                                    else:
                                                        if kostka == 8 and faris_potylice == 0:
                                                            $ faris_potylice = 1
                                                            $ faris_karty += 1
                                                            jump los_faris31_speedfight41
                                                        else:
                                                            jump los_faris31_speedfight41

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_brzuch
                        $ faris_mana -= 5
                        "{i}*Faris NyanNyan próbowała wykonać atak wymierzony w brzuch*{/i}"
                        hide p_brzuch
                        jump start_speedfight41

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/brzuch.mp3"
                        show p_brzuch
                        $ faris_mana -= 5
                        $ luszcz_hp_now -= 7
                        "{i}*Faris NyanNyan wykonuje atak wymierzony w brzuch*{/i}"
                        hide p_brzuch

                        jump start_speedfight41
                    else:
                        play sound "audio/sfx/brzuch.mp3"
                        show p_brzuch
                        $ faris_mana -= 5
                        "{i}*Faris NyanNyan wykonuje atak wymierzony w brzuch*{/i}"
                        show screen luszcz_karty_screen
                        label brzuch1_speedfight41:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight41
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz41_speedfight41:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz41_speedfight41
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz41_speedfight41
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz41_speedfight41
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz41_speedfight41
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz41_speedfight41
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz41_speedfight41
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz41_speedfight41
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz41_speedfight41
                                                                            else:
                                                                                jump los_luszcz41_speedfight41

                                        $ luszcz_hp_now -= 7

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_brzuch
                                        jump start_speedfight41
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight41
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz42_speedfight41:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz42_speedfight41
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz42_speedfight41
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz42_speedfight41
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz42_speedfight41
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz42_speedfight41
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz42_speedfight41
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz42_speedfight41
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz42_speedfight41
                                                                            else:
                                                                                jump los_luszcz42_speedfight41

                                        $ luszcz_hp_now -= 11

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_brzuch
                                        jump start_speedfight41

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight41
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz43_speedfight41:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz43_speedfight41
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz43_speedfight41
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz43_speedfight41
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz43_speedfight41
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz43_speedfight41
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz43_speedfight41
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz43_speedfight41
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz43_speedfight41
                                                                            else:
                                                                                jump los_luszcz43_speedfight41
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_brzuch
                                        jump start_speedfight41
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight41
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz44_speedfight41:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz44_speedfight41
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz44_speedfight41
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz44_speedfight41
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz44_speedfight41
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz44_speedfight41
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz44_speedfight41
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz44_speedfight41
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz44_speedfight41
                                                                            else:
                                                                                jump los_luszcz44_speedfight41

                                        $ faris_shp_now -= 10
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_brzuch
                                        jump start_speedfight41

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/brzuch.mp3"
                                    $ luszcz_hp_now -= 7
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_brzuch

                                    jump start_speedfight41
                
                else:
                    if faris_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if faris_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ faris_karty -= 1
                        label los_faris32_speedfight41:
                            if faris_karty == 4:
                                $ faris_brzuch = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and faris_skala == 0:
                                    $ faris_skala = 1
                                    $ faris_karty += 1
                                    jump los_faris32_speedfight41
                                else:
                                    if kostka == 2 and faris_steeeeal == 0:
                                        $ faris_steeeeal = 1
                                        $ faris_karty += 1
                                        jump los_faris32_speedfight41
                                    else:
                                        if kostka == 3 and faris_drill == 0:
                                            $ faris_drill = 1
                                            $ faris_karty += 1
                                            jump los_faris32_speedfight41
                                        else:
                                            if kostka == 4 and faris_rece == 0:
                                                $ faris_rece = 1
                                                $ faris_karty += 1
                                                jump los_faris32_speedfight41
                                            else:
                                                if kostka == 5 and faris_stopy == 0:
                                                    $ faris_stopy = 1
                                                    $ faris_karty += 1
                                                    jump los_faris32_speedfight41
                                                else:
                                                    if kostka == 6 and faris_kolano == 0:
                                                        $ faris_kolano = 1
                                                        $ faris_karty += 1
                                                        jump los_faris32_speedfight41
                                                    else:
                                                        if kostka == 7 and faris_brzuch == 0:
                                                            $ faris_brzuch = 1
                                                            $ faris_karty += 1
                                                            jump los_faris32_speedfight41
                                                        else:
                                                            if kostka == 8 and faris_potylice == 0:
                                                                $ faris_potylice = 1
                                                                $ faris_karty += 1
                                                                jump los_faris32_speedfight41
                                                            else:
                                                                jump los_faris32_speedfight41

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_brzuch
                            $ faris_mana -= 5
                            "{i}*Faris NyanNyan próbowała wykonać atak wymierzony w brzuch*{/i}"
                            hide p_brzuch
                            jump start_speedfight41

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/brzuch.mp3"
                            show p_brzuch
                            $ faris_mana -= 5
                            $ luszcz_hp_now -= 7
                            "{i}*Faris NyanNyan wykonuje atak wymierzony w brzuch*{/i}"
                            hide p_brzuch

                            jump start_speedfight41
                        else:
                            play sound "audio/sfx/brzuch.mp3"
                            show p_brzuch
                            $ faris_mana -= 5
                            "{i}*Faris NyanNyan wykonuje atak wymierzony w brzuch*{/i}"
                            show screen luszcz_karty_screen
                            label brzuch2_speedfight41:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight41
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz51_speedfight41:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz51_speedfight41
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz51_speedfight41
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz51_speedfight41
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz51_speedfight41
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz51_speedfight41
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz51_speedfight41
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz51_speedfight41
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz51_speedfight41
                                                                                else:
                                                                                    jump los_luszcz51_speedfight41

                                            $ luszcz_hp_now -= 7

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_brzuch
                                            jump start_speedfight41
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight41
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz52_speedfight41:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz52_speedfight41
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz52_speedfight41
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz52_speedfight41
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz52_speedfight41
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz52_speedfight41
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz52_speedfight41
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz52_speedfight41
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz52_speedfight41
                                                                                else:
                                                                                    jump los_luszcz52_speedfight41

                                            $ luszcz_hp_now -= 11

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_brzuch
                                            jump start_speedfight41

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight41
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz53_speedfight41:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz53_speedfight41
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz53_speedfight41
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz53_speedfight41
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz53_speedfight41
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz53_speedfight41
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz53_speedfight41
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz53_speedfight41
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz53_speedfight41
                                                                                else:
                                                                                    jump los_luszcz53_speedfight41
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_brzuch
                                            jump start_speedfight41
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight41
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz54_speedfight41:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz54_speedfight41
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz54_speedfight41
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz54_speedfight41
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz54_speedfight41
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz54_speedfight41
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz54_speedfight41
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz54_speedfight41
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz54_speedfight41
                                                                                else:
                                                                                    jump los_luszcz54_speedfight41

                                            $ faris_shp_now -= 10
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_brzuch
                                            jump start_speedfight41

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/brzuch.mp3"
                                        $ luszcz_hp_now -= 7
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_brzuch

                                        jump start_speedfight41

            if faris_rece == 1 and faris_mana >= 8 and faris_shp_now + 6 <= faris_shp:
                if faris_mana == 10:
                    $ faris_karty -= 1
                    label los_faris6_speedfight41:
                        if faris_karty == 4:
                            $ faris_rece = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and faris_skala == 0:
                                $ faris_skala = 1
                                $ faris_karty += 1
                                jump los_faris6_speedfight41
                            else:
                                if kostka == 2 and faris_steeeeal == 0:
                                    $ faris_steeeeal = 1
                                    $ faris_karty += 1
                                    jump los_faris6_speedfight41
                                else:
                                    if kostka == 3 and faris_drill == 0:
                                        $ faris_drill = 1
                                        $ faris_karty += 1
                                        jump los_faris6_speedfight41
                                    else:
                                        if kostka == 4 and faris_rece == 0:
                                            $ faris_rece = 1
                                            $ faris_karty += 1
                                            jump los_faris6_speedfight41
                                        else:
                                            if kostka == 5 and faris_stopy == 0:
                                                $ faris_stopy = 1
                                                $ faris_karty += 1
                                                jump los_faris6_speedfight41
                                            else:
                                                if kostka == 6 and faris_kolano == 0:
                                                    $ faris_kolano = 1
                                                    $ faris_karty += 1
                                                    jump los_faris6_speedfight41
                                                else:
                                                    if kostka == 7 and faris_brzuch == 0:
                                                        $ faris_brzuch = 1
                                                        $ faris_karty += 1
                                                        jump los_faris6_speedfight41
                                                    else:
                                                        if kostka == 8 and faris_potylice == 0:
                                                            $ faris_potylice = 1
                                                            $ faris_karty += 1
                                                            jump los_faris6_speedfight41
                                                        else:
                                                            jump los_faris6_speedfight41

                    if faris_shp_now + 4 > faris_shp:
                        $ faris_shp_now = faris_shp
                    else:
                        $ faris_shp_now += 4
                    $ faris_mana -= 8
                    play sound "audio/sfx/heal.mp3"
                    show p_rece
                    "{i}*Faris NyanNyan użyła umięjetności ”Ręce, które leczą”*{/i}"
                    hide p_rece
                    jump start_speedfight41
                
                else:
                    if faris_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if faris_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ faris_karty -= 1
                        label los_faris7_speedfight41:
                            if faris_karty == 4:
                                $ faris_rece = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and faris_skala == 0:
                                    $ faris_skala = 1
                                    $ faris_karty += 1
                                    jump los_faris7_speedfight41
                                else:
                                    if kostka == 2 and faris_steeeeal == 0:
                                        $ faris_steeeeal = 1
                                        $ faris_karty += 1
                                        jump los_faris7_speedfight41
                                    else:
                                        if kostka == 3 and faris_drill == 0:
                                            $ faris_drill = 1
                                            $ faris_karty += 1
                                            jump los_faris7_speedfight41
                                        else:
                                            if kostka == 4 and faris_rece == 0:
                                                $ faris_rece = 1
                                                $ faris_karty += 1
                                                jump los_faris7_speedfight41
                                            else:
                                                if kostka == 5 and faris_stopy == 0:
                                                    $ faris_stopy = 1
                                                    $ faris_karty += 1
                                                    jump los_faris7_speedfight41
                                                else:
                                                    if kostka == 6 and faris_kolano == 0:
                                                        $ faris_kolano = 1
                                                        $ faris_karty += 1
                                                        jump los_faris7_speedfight41
                                                    else:
                                                        if kostka == 7 and faris_brzuch == 0:
                                                            $ faris_brzuch = 1
                                                            $ faris_karty += 1
                                                            jump los_faris7_speedfight41
                                                        else:
                                                            if kostka == 8 and faris_potylice == 0:
                                                                $ faris_potylice = 1
                                                                $ faris_karty += 1
                                                                jump los_faris7_speedfight41
                                                            else:
                                                                jump los_faris7_speedfight41
                        if faris_shp_now + 4 > faris_shp:
                            $ faris_shp_now = faris_shp
                        else:
                            $ faris_shp_now += 4
                        $ faris_mana -= 8
                        play sound "audio/sfx/heal.mp3"
                        show p_rece
                        "{i}*Faris NyanNyan użyła umięjetności ”Ręce, które leczą”*{/i}"
                        hide p_rece
                        jump start_speedfight41

            if faris_kolano == 1 and faris_mana >= 3:
                if faris_mana == 10:
                    $ faris_karty -= 1
                    label los_faris26_speedfight41:
                        if faris_karty == 4:
                            $ faris_kolano = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and faris_skala == 0:
                                $ faris_skala = 1
                                $ faris_karty += 1
                                jump los_faris26_speedfight41
                            else:
                                if kostka == 2 and faris_steeeeal == 0:
                                    $ faris_steeeeal = 1
                                    $ faris_karty += 1
                                    jump los_faris26_speedfight41
                                else:
                                    if kostka == 3 and faris_drill == 0:
                                        $ faris_drill = 1
                                        $ faris_karty += 1
                                        jump los_faris26_speedfight41
                                    else:
                                        if kostka == 4 and faris_rece == 0:
                                            $ faris_rece = 1
                                            $ faris_karty += 1
                                            jump los_faris26_speedfight41
                                        else:
                                            if kostka == 5 and faris_stopy == 0:
                                                $ faris_stopy = 1
                                                $ faris_karty += 1
                                                jump los_faris26_speedfight41
                                            else:
                                                if kostka == 6 and faris_kolano == 0:
                                                    $ faris_kolano = 1
                                                    $ faris_karty += 1
                                                    jump los_faris26_speedfight41
                                                else:
                                                    if kostka == 7 and faris_brzuch == 0:
                                                        $ faris_brzuch = 1
                                                        $ faris_karty += 1
                                                        jump los_faris26_speedfight41
                                                    else:
                                                        if kostka == 8 and faris_potylice == 0:
                                                            $ faris_potylice = 1
                                                            $ faris_karty += 1
                                                            jump los_faris26_speedfight41
                                                        else:
                                                            jump los_faris26_speedfight41

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_kolano
                        $ faris_mana -= 3
                        "{i}*Faris NyanNyan próbowała wykonać atak wymierzony w kolano*{/i}"
                        hide p_kolano
                        jump start_speedfight41

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/kolano.mp3"
                        show p_kolano
                        $ faris_mana -= 3
                        $ luszcz_hp_now -= 4
                        "{i}*Faris NyanNyan wykonuje atak wymierzony w kolano*{/i}"
                        hide p_kolano

                        jump start_speedfight41
                    else:
                        play sound "audio/sfx/kolano.mp3"
                        show p_kolano
                        $ faris_mana -= 3
                        "{i}*Faris NyanNyan wykonuje atak wymierzony w kolano*{/i}"
                        show screen luszcz_karty_screen
                        label kolano1_speedfight41:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight41
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz103_speedfight41:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz103_speedfight41
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz103_speedfight41
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz103_speedfight41
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz103_speedfight41
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz103_speedfight41
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz103_speedfight41
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz103_speedfight41
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz103_speedfight41
                                                                            else:
                                                                                jump los_luszcz103_speedfight41

                                        $ luszcz_hp_now -= 5

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_kolano
                                        jump start_speedfight41
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight41
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz104_speedfight41:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz104_speedfight41
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz104_speedfight41
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz104_speedfight41
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz104_speedfight41
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz104_speedfight41
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz104_speedfight41
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz104_speedfight41
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz104_speedfight41
                                                                            else:
                                                                                jump los_luszcz104_speedfight41

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_kolano
                                        jump start_speedfight41

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight41
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz105_speedfight41:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz105_speedfight41
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz105_speedfight41
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz105_speedfight41
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz105_speedfight41
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz105_speedfight41
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz105_speedfight41
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz105_speedfight41
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz105_speedfight41
                                                                            else:
                                                                                jump los_luszcz105_speedfight41

                                        $ faris_shp_now -= 7
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_kolano
                                        jump start_speedfight41
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight41
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz106_speedfight41:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz106_speedfight41
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz106_speedfight41
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz106_speedfight41
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz106_speedfight41
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz106_speedfight41
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz106_speedfight41
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz106_speedfight41
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz106_speedfight41
                                                                            else:
                                                                                jump los_luszcz106_speedfight41

                                        $ luszcz_hp_now -= 4
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_kolano
                                        jump start_speedfight41

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/kolano.mp3"
                                    $ luszcz_hp_now -= 4
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_kolano

                                    jump start_speedfight41
                
                else:
                    if faris_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if faris_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ faris_karty -= 1
                        label los_faris27_speedfight41:
                            if faris_karty == 4:
                                $ faris_kolano = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and faris_skala == 0:
                                    $ faris_skala = 1
                                    $ faris_karty += 1
                                    jump los_faris27_speedfight41
                                else:
                                    if kostka == 2 and faris_steeeeal == 0:
                                        $ faris_steeeeal = 1
                                        $ faris_karty += 1
                                        jump los_faris27_speedfight41
                                    else:
                                        if kostka == 3 and faris_drill == 0:
                                            $ faris_drill = 1
                                            $ faris_karty += 1
                                            jump los_faris27_speedfight41
                                        else:
                                            if kostka == 4 and faris_rece == 0:
                                                $ faris_rece = 1
                                                $ faris_karty += 1
                                                jump los_faris27_speedfight41
                                            else:
                                                if kostka == 5 and faris_stopy == 0:
                                                    $ faris_stopy = 1
                                                    $ faris_karty += 1
                                                    jump los_faris27_speedfight41
                                                else:
                                                    if kostka == 6 and faris_kolano == 0:
                                                        $ faris_kolano = 1
                                                        $ faris_karty += 1
                                                        jump los_faris27_speedfight41
                                                    else:
                                                        if kostka == 7 and faris_brzuch == 0:
                                                            $ faris_brzuch = 1
                                                            $ faris_karty += 1
                                                            jump los_faris27_speedfight41
                                                        else:
                                                            if kostka == 8 and faris_potylice == 0:
                                                                $ faris_potylice = 1
                                                                $ faris_karty += 1
                                                                jump los_faris27_speedfight41
                                                            else:
                                                                jump los_faris27_speedfight41

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_kolano
                            $ faris_mana -= 3
                            "{i}*Faris NyanNyan próbowała wykonać atak wymierzony w kolano*{/i}"
                            hide p_kolano
                            jump start_speedfight41

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/kolano.mp3"
                            show p_kolano
                            $ faris_mana -= 3
                            $ luszcz_hp_now -= 4
                            "{i}*Faris NyanNyan wykonuje atak wymierzony w kolano*{/i}"
                            hide p_kolano

                            jump start_speedfight41
                        else:
                            play sound "audio/sfx/kolano.mp3"
                            show p_kolano
                            $ faris_mana -= 3
                            "{i}*Faris NyanNyan wykonuje atak wymierzony w kolano*{/i}"
                            show screen luszcz_karty_screen
                            label kolano2_speedfight41:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight41
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz30_speedfight41:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz30_speedfight41
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz30_speedfight41
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz30_speedfight41
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz30_speedfight41
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz30_speedfight41
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz30_speedfight41
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz30_speedfight41
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz30_speedfight41
                                                                                else:
                                                                                    jump los_luszcz30_speedfight41

                                            $ luszcz_hp_now -= 5

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_kolano
                                            jump start_speedfight41
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight41
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz31_speedfight41:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz31_speedfight41
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz31_speedfight41
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz31_speedfight41
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz31_speedfight41
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz31_speedfight41
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz31_speedfight41
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz31_speedfight41
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz31_speedfight41
                                                                                else:
                                                                                    jump los_luszcz31_speedfight41

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_kolano
                                            jump start_speedfight41

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight41
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz32_speedfight41:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz32_speedfight41
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz32_speedfight41
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz32_speedfight41
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz32_speedfight41
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz32_speedfight41
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz32_speedfight41
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz32_speedfight41
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz32_speedfight41
                                                                                else:
                                                                                    jump los_luszcz32_speedfight41

                                            $ faris_shp_now -= 7
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_kolano
                                            jump start_speedfight41
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight41
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz33_speedfight41:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz33_speedfight41
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz33_speedfight41
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz33_speedfight41
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz33_speedfight41
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz33_speedfight41
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz33_speedfight41
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz33_speedfight41
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz33_speedfight41
                                                                                else:
                                                                                    jump los_luszcz33_speedfight41

                                            $ luszcz_hp_now -= 4
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_kolano
                                            jump start_speedfight41

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/kolano.mp3"
                                        $ luszcz_hp_now -= 4
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_kolano

                                        jump start_speedfight41

            if faris_steeeeal == 1 and faris_mana >= 3 and luszcz_mana >= 4:
                if faris_mana == 10:
                    $ faris_karty -= 1
                    label los_faris4_speedfight41:
                        if faris_karty == 4:
                            $ faris_steeeeal = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and faris_skala == 0:
                                $ faris_skala = 1
                                $ faris_karty += 1
                                jump los_faris4_speedfight41
                            else:
                                if kostka == 2 and faris_steeeeal == 0:
                                    $ faris_steeeeal = 1
                                    $ faris_karty += 1
                                    jump los_faris4_speedfight41
                                else:
                                    if kostka == 3 and faris_drill == 0:
                                        $ faris_drill = 1
                                        $ faris_karty += 1
                                        jump los_faris4_speedfight41
                                    else:
                                        if kostka == 4 and faris_rece == 0:
                                            $ faris_rece = 1
                                            $ faris_karty += 1
                                            jump los_faris4_speedfight41
                                        else:
                                            if kostka == 5 and faris_stopy == 0:
                                                $ faris_stopy = 1
                                                $ faris_karty += 1
                                                jump los_faris4_speedfight41
                                            else:
                                                if kostka == 6 and faris_kolano == 0:
                                                    $ faris_kolano = 1
                                                    $ faris_karty += 1
                                                    jump los_faris4_speedfight41
                                                else:
                                                    if kostka == 7 and faris_brzuch == 0:
                                                        $ faris_brzuch = 1
                                                        $ faris_karty += 1
                                                        jump los_faris4_speedfight41
                                                    else:
                                                        if kostka == 8 and faris_potylice == 0:
                                                            $ faris_potylice = 1
                                                            $ faris_karty += 1
                                                            jump los_faris4_speedfight41
                                                        else:
                                                            jump los_faris4_speedfight41

                    if faris_mana + luszcz_mana // 2 <= 10:
                        $ faris_mana = faris_mana + luszcz_mana // 2
                    else:
                        $ faris_mana = 10
                    
                    $ luszcz_mana = luszcz_mana // 2
                    $ faris_mana -= 3
                    play sound "audio/sfx/steal.mp3"
                    show p_steeeeal
                    "{i}*Faris NyanNyan użyła umięjetności ”Steeeeal”*{/i}"
                    hide p_steeeeal
                    jump start_speedfight41
                
                else:
                    if faris_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if faris_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ faris_karty -= 1
                        label los_faris5_speedfight41:
                            if faris_karty == 4:
                                $ faris_steeeeal = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and faris_skala == 0:
                                    $ faris_skala = 1
                                    $ faris_karty += 1
                                    jump los_faris5_speedfight41
                                else:
                                    if kostka == 2 and faris_steeeeal == 0:
                                        $ faris_steeeeal = 1
                                        $ faris_karty += 1
                                        jump los_faris5_speedfight41
                                    else:
                                        if kostka == 3 and faris_drill == 0:
                                            $ faris_drill = 1
                                            $ faris_karty += 1
                                            jump los_faris5_speedfight41
                                        else:
                                            if kostka == 4 and faris_rece == 0:
                                                $ faris_rece = 1
                                                $ faris_karty += 1
                                                jump los_faris5_speedfight41
                                            else:
                                                if kostka == 5 and faris_stopy == 0:
                                                    $ faris_stopy = 1
                                                    $ faris_karty += 1
                                                    jump los_faris5_speedfight41
                                                else:
                                                    if kostka == 6 and faris_kolano == 0:
                                                        $ faris_kolano = 1
                                                        $ faris_karty += 1
                                                        jump los_faris5_speedfight41
                                                    else:
                                                        if kostka == 7 and faris_brzuch == 0:
                                                            $ faris_brzuch = 1
                                                            $ faris_karty += 1
                                                            jump los_faris5_speedfight41
                                                        else:
                                                            if kostka == 8 and faris_potylice == 0:
                                                                $ faris_potylice = 1
                                                                $ faris_karty += 1
                                                                jump los_faris5_speedfight41
                                                            else:
                                                                jump los_faris5_speedfight41
                        if faris_mana + luszcz_mana // 2 <= 10:
                            $ faris_mana = faris_mana + luszcz_mana // 2
                        else:
                            $ faris_mana = 10
                        
                        $ luszcz_mana = luszcz_mana // 2
                        $ faris_mana -= 3
                        play sound "audio/sfx/steal.mp3"
                        show p_steeeeal
                        "{i}*Faris NyanNyan użyła umięjetności ”Steeeeal”*{/i}"
                        hide p_steeeeal
                        jump start_speedfight41
            
            if faris_stopy == 1 and faris_mana >= 1:
                if faris_mana == 10:
                    $ faris_karty -= 1
                    label los_faris8_speedfight41:
                        if faris_karty == 4:
                            $ faris_stopy = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and faris_skala == 0:
                                $ faris_skala = 1
                                $ faris_karty += 1
                                jump los_faris8_speedfight41
                            else:
                                if kostka == 2 and faris_steeeeal == 0:
                                    $ faris_steeeeal = 1
                                    $ faris_karty += 1
                                    jump los_faris8_speedfight41
                                else:
                                    if kostka == 3 and faris_drill == 0:
                                        $ faris_drill = 1
                                        $ faris_karty += 1
                                        jump los_faris8_speedfight41
                                    else:
                                        if kostka == 4 and faris_rece == 0:
                                            $ faris_rece = 1
                                            $ faris_karty += 1
                                            jump los_faris8_speedfight41
                                        else:
                                            if kostka == 5 and faris_stopy == 0:
                                                $ faris_stopy = 1
                                                $ faris_karty += 1
                                                jump los_faris8_speedfight41
                                            else:
                                                if kostka == 6 and faris_kolano == 0:
                                                    $ faris_kolano = 1
                                                    $ faris_karty += 1
                                                    jump los_faris8_speedfight41
                                                else:
                                                    if kostka == 7 and faris_brzuch == 0:
                                                        $ faris_brzuch = 1
                                                        $ faris_karty += 1
                                                        jump los_faris8_speedfight41
                                                    else:
                                                        if kostka == 8 and faris_potylice == 0:
                                                            $ faris_potylice = 1
                                                            $ faris_karty += 1
                                                            jump los_faris8_speedfight41
                                                        else:
                                                            jump los_faris8_speedfight41

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_stopy
                        $ faris_mana -= 1
                        "{i}*Faris NyanNyan próbowała wykonać atak wymierzony w stopy*{/i}"
                        hide p_stopy
                        jump start_speedfight41

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/stopy.mp3"
                        show p_stopy
                        $ faris_mana -= 1
                        $ luszcz_hp_now -= 1
                        "{i}*Faris NyanNyan wykonuje atak wymierzony w stopy*{/i}"
                        hide p_stopy

                        jump start_speedfight41
                    else:
                        play sound "audio/sfx/stopy.mp3"
                        show p_stopy
                        $ faris_mana -= 1
                        "{i}*Faris NyanNyan wykonuje atak wymierzony w stopy*{/i}"
                        show screen luszcz_karty_screen
                        label stopy1_speedfight41:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight41
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz9_speedfight41:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz9_speedfight41
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz9_speedfight41
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz9_speedfight41
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz9_speedfight41
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz9_speedfight41
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz9_speedfight41
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz9_speedfight41
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz9_speedfight41
                                                                            else:
                                                                                jump los_luszcz9_speedfight41

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_stopy
                                        jump start_speedfight41
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight41
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz10_speedfight41:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz10_speedfight41
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz10_speedfight41
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz10_speedfight41
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz10_speedfight41
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz10_speedfight41
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz10_speedfight41
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz10_speedfight41
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz10_speedfight41
                                                                            else:
                                                                                jump los_luszcz10_speedfight41

                                        $ faris_shp_now -= 4

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_stopy
                                        jump start_speedfight41

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight41
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz11_speedfight41:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz11_speedfight41
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz11_speedfight41
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz11_speedfight41
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz11_speedfight41
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz11_speedfight41
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz11_speedfight41
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz11_speedfight41
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz11_speedfight41
                                                                            else:
                                                                                jump los_luszcz11_speedfight41

                                        $ luszcz_hp_now -= 1
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_stopy
                                        jump start_speedfight41
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight41
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz12_speedfight41:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz12_speedfight41
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz12_speedfight41
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz12_speedfight41
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz12_speedfight41
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz12_speedfight41
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz12_speedfight41
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz12_speedfight41
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz12_speedfight41
                                                                            else:
                                                                                jump los_luszcz12_speedfight41

                                        $ luszcz_hp_now -= 11
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_stopy
                                        jump start_speedfight41

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/stopy.mp3"
                                    $ luszcz_hp_now -= 1
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_stopy

                                    jump start_speedfight41
                
                else:
                    if faris_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if faris_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ faris_karty -= 1
                        label los_faris9_speedfight41:
                            if faris_karty == 4:
                                $ faris_stopy = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and faris_skala == 0:
                                    $ faris_skala = 1
                                    $ faris_karty += 1
                                    jump los_faris9_speedfight41
                                else:
                                    if kostka == 2 and faris_steeeeal == 0:
                                        $ faris_steeeeal = 1
                                        $ faris_karty += 1
                                        jump los_faris9_speedfight41
                                    else:
                                        if kostka == 3 and faris_drill == 0:
                                            $ faris_drill = 1
                                            $ faris_karty += 1
                                            jump los_faris9_speedfight41
                                        else:
                                            if kostka == 4 and faris_rece == 0:
                                                $ faris_rece = 1
                                                $ faris_karty += 1
                                                jump los_faris9_speedfight41
                                            else:
                                                if kostka == 5 and faris_stopy == 0:
                                                    $ faris_stopy = 1
                                                    $ faris_karty += 1
                                                    jump los_faris9_speedfight41
                                                else:
                                                    if kostka == 6 and faris_kolano == 0:
                                                        $ faris_kolano = 1
                                                        $ faris_karty += 1
                                                        jump los_faris9_speedfight41
                                                    else:
                                                        if kostka == 7 and faris_brzuch == 0:
                                                            $ faris_brzuch = 1
                                                            $ faris_karty += 1
                                                            jump los_faris9_speedfight41
                                                        else:
                                                            if kostka == 8 and faris_potylice == 0:
                                                                $ faris_potylice = 1
                                                                $ faris_karty += 1
                                                                jump los_faris9_speedfight41
                                                            else:
                                                                jump los_faris9_speedfight41

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_stopy
                            $ faris_mana -= 1
                            "{i}*Faris NyanNyan próbowała wykonać atak wymierzony w stopy*{/i}"
                            hide p_stopy
                            jump start_speedfight41

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/stopy.mp3"
                            show p_stopy
                            $ faris_mana -= 1
                            $ luszcz_hp_now -= 1
                            "{i}*Faris NyanNyan wykonuje atak wymierzony w stopy*{/i}"
                            hide p_stopy

                            jump start_speedfight41
                        else:
                            play sound "audio/sfx/stopy.mp3"
                            show p_stopy
                            $ faris_mana -= 1
                            "{i}*Faris NyanNyan wykonuje atak wymierzony w stopy*{/i}"
                            show screen luszcz_karty_screen
                            label stopy2_speedfight41:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight41
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz13_speedfight41:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz13_speedfight41
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz13_speedfight41
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz13_speedfight41
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz13_speedfight41
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz13_speedfight41
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz13_speedfight41
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz13_speedfight41
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz13_speedfight41
                                                                                else:
                                                                                    jump los_luszcz13_speedfight41

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_stopy
                                            jump start_speedfight41
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight41
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz14_speedfight41:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz14_speedfight41
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz14_speedfight41
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz14_speedfight41
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz14_speedfight41
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz14_speedfight41
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz14_speedfight41
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz14_speedfight41
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz14_speedfight41
                                                                                else:
                                                                                    jump los_luszcz14_speedfight41

                                            $ faris_shp_now -= 4

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_stopy
                                            jump start_speedfight41

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight41
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz15_speedfight41:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz15_speedfight41
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz15_speedfight41
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz15_speedfight41
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz15_speedfight41
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz15_speedfight41
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz15_speedfight41
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz15_speedfight41
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz15_speedfight41
                                                                                else:
                                                                                    jump los_luszcz15_speedfight41

                                            $ luszcz_hp_now -= 1
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_stopy
                                            jump start_speedfight41
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight41
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz16_speedfight41:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz16_speedfight41
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz16_speedfight41
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz16_speedfight41
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz16_speedfight41
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz16_speedfight41
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz16_speedfight41
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz16_speedfight41
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz16_speedfight41
                                                                                else:
                                                                                    jump los_luszcz16_speedfight41

                                            $ luszcz_hp_now -= 11
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_stopy
                                            jump start_speedfight41

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/stopy.mp3"
                                        $ luszcz_hp_now -= 1
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_stopy

                                        jump start_speedfight41

            if faris_skala == 1 and faris_mana >= 4:
                if faris_mana == 10:
                    $ faris_karty -= 1
                    label los_faris2_speedfight41:
                        if faris_karty == 4:
                            $ faris_skala = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and faris_skala == 0:
                                $ faris_skala = 1
                                $ faris_karty += 1
                                jump los_faris2_speedfight41
                            else:
                                if kostka == 2 and faris_steeeeal == 0:
                                    $ faris_steeeeal = 1
                                    $ faris_karty += 1
                                    jump los_faris2_speedfight41
                                else:
                                    if kostka == 3 and faris_drill == 0:
                                        $ faris_drill = 1
                                        $ faris_karty += 1
                                        jump los_faris2_speedfight41
                                    else:
                                        if kostka == 4 and faris_rece == 0:
                                            $ faris_rece = 1
                                            $ faris_karty += 1
                                            jump los_faris2_speedfight41
                                        else:
                                            if kostka == 5 and faris_stopy == 0:
                                                $ faris_stopy = 1
                                                $ faris_karty += 1
                                                jump los_faris2_speedfight41
                                            else:
                                                if kostka == 6 and faris_kolano == 0:
                                                    $ faris_kolano = 1
                                                    $ faris_karty += 1
                                                    jump los_faris2_speedfight41
                                                else:
                                                    if kostka == 7 and faris_brzuch == 0:
                                                        $ faris_brzuch = 1
                                                        $ faris_karty += 1
                                                        jump los_faris2_speedfight41
                                                    else:
                                                        if kostka == 8 and faris_potylice == 0:
                                                            $ faris_potylice = 1
                                                            $ faris_karty += 1
                                                            jump los_faris2_speedfight41
                                                        else:
                                                            jump los_faris2_speedfight41
                    $ faris_tarcza = 3
                    $ faris_mana -= 4
                    play sound "audio/sfx/shield.mp3"
                    show p_skala
                    "{i}*Faris NyanNyan użyła umięjetności ”Twardy jak Skała”*{/i}"
                    hide p_skala
                    jump start_speedfight41
                
                else:
                    if faris_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if faris_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ faris_karty -= 1
                        label los_faris3_speedfight41:
                            if faris_karty == 4:
                                $ faris_skala = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and faris_skala == 0:
                                    $ faris_skala = 1
                                    $ faris_karty += 1
                                    jump los_faris3_speedfight41
                                else:
                                    if kostka == 2 and faris_steeeeal == 0:
                                        $ faris_steeeeal = 1
                                        $ faris_karty += 1
                                        jump los_faris3_speedfight41
                                    else:
                                        if kostka == 3 and faris_drill == 0:
                                            $ faris_drill = 1
                                            $ faris_karty += 1
                                            jump los_faris3_speedfight41
                                        else:
                                            if kostka == 4 and faris_rece == 0:
                                                $ faris_rece = 1
                                                $ faris_karty += 1
                                                jump los_faris3_speedfight41
                                            else:
                                                if kostka == 5 and faris_stopy == 0:
                                                    $ faris_stopy = 1
                                                    $ faris_karty += 1
                                                    jump los_faris3_speedfight41
                                                else:
                                                    if kostka == 6 and faris_kolano == 0:
                                                        $ faris_kolano = 1
                                                        $ faris_karty += 1
                                                        jump los_faris3_speedfight41
                                                    else:
                                                        if kostka == 7 and faris_brzuch == 0:
                                                            $ faris_brzuch = 1
                                                            $ faris_karty += 1
                                                            jump los_faris3_speedfight41
                                                        else:
                                                            if kostka == 8 and faris_potylice == 0:
                                                                $ faris_potylice = 1
                                                                $ faris_karty += 1
                                                                jump los_faris3_speedfight41
                                                            else:
                                                                jump los_faris3_speedfight41
                        $ faris_tarcza = 3
                        $ faris_mana -= 4
                        play sound "audio/sfx/shield.mp3"
                        show p_skala
                        "{i}*Faris NyanNyan użyła umięjetności ”Twardy jak Skała”*{/i}"
                        hide p_skala
                        jump start_speedfight41

            jump start_speedfight41