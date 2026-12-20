label speedfight21_stats:
    default ram_shp = 30
    default ram_shp_now = ram_shp
    default ram_karty = 0
    default ram_mana = 0
    default ram_zrodelko = 1
    default ram_tarcza = 0

    default ram_skala = 0
    default ram_steeeeal = 0
    default ram_drill = 0
    default ram_rece = 0
    default ram_stopy = 0
    default ram_kolano = 0
    default ram_brzuch = 0
    default ram_potylice = 0
    

label speedfight21:
    label wybor_speedfight21:
        play music "audio/music/ram_fight.mp3"
        scene bg bal13
        show ram fight zorder 10 at wrog3
        show screen ram_speedstats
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

        $ ram_shp_now = ram_shp
        $ ram_mana = 0
        $ ram_zrodelko = 1
        $ ram_karty = 0
        $ ram_tarcza = 0

        $ ram_skala = 0
        $ ram_steeeeal = 0
        $ ram_drill = 0
        $ ram_rece = 0
        $ ram_stopy = 0
        $ ram_kolano = 0
        $ ram_brzuch = 0
        $ ram_potylice = 0

        if przebranie == 1:
            show luszcz fight1 zorder 10 at sojusznik3
        else:
            if przebranie == 2:
                show luszcz fight2 zorder 10 at sojusznik3
            else:
                show luszcz fight3 zorder 10 at sojusznik3

        burmistrz "Zaczynajmny!"

        label los_luszcz_speedfight21:
            if luszcz_karty == 4:
                jump los_ram_speedfight21
            else:
                $ kostka = renpy.random.randint(1, 8)
                if kostka == 1 and luszcz_skala == 0:
                    $ luszcz_skala = 1
                    $ luszcz_karty += 1
                    jump los_luszcz_speedfight21
                else:
                    if kostka == 2 and luszcz_steeeeal == 0:
                        $ luszcz_steeeeal = 1
                        $ luszcz_karty += 1
                        jump los_luszcz_speedfight21
                    else:
                        if kostka == 3 and luszcz_drill == 0:
                            $ luszcz_drill = 1
                            $ luszcz_karty += 1
                            jump los_luszcz_speedfight21
                        else:
                            if kostka == 4 and luszcz_rece == 0:
                                $ luszcz_rece = 1
                                $ luszcz_karty += 1
                                jump los_luszcz_speedfight21
                            else:
                                if kostka == 5 and luszcz_stopy == 0:
                                    $ luszcz_stopy = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz_speedfight21
                                else:
                                    if kostka == 6 and luszcz_kolano == 0:
                                        $ luszcz_kolano = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz_speedfight21
                                    else:
                                        if kostka == 7 and luszcz_brzuch == 0:
                                            $ luszcz_brzuch = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz_speedfight21
                                        else:
                                            if kostka == 8 and luszcz_potylice == 0:
                                                $ luszcz_potylice = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz_speedfight21
                                            else:
                                                jump los_luszcz_speedfight21

        label los_ram_speedfight21:
            if ram_karty == 4:
                jump start_speedfight21
            else:
                $ kostka = renpy.random.randint(1, 8)
                if kostka == 1 and ram_skala == 0:
                    $ ram_skala = 1
                    $ ram_karty += 1
                    jump los_ram_speedfight21
                else:
                    if kostka == 2 and ram_steeeeal == 0:
                        $ ram_steeeeal = 1
                        $ ram_karty += 1
                        jump los_ram_speedfight21
                    else:
                        if kostka == 3 and ram_drill == 0:
                            $ ram_drill = 1
                            $ ram_karty += 1
                            jump los_ram_speedfight21
                        else:
                            if kostka == 4 and ram_rece == 0:
                                $ ram_rece = 1
                                $ ram_karty += 1
                                jump los_ram_speedfight21
                            else:
                                if kostka == 5 and ram_stopy == 0:
                                    $ ram_stopy = 1
                                    $ ram_karty += 1
                                    jump los_ram_speedfight21
                                else:
                                    if kostka == 6 and ram_kolano == 0:
                                        $ ram_kolano = 1
                                        $ ram_karty += 1
                                        jump los_ram_speedfight21
                                    else:
                                        if kostka == 7 and ram_brzuch == 0:
                                            $ ram_brzuch = 1
                                            $ ram_karty += 1
                                            jump los_ram_speedfight21
                                        else:
                                            if kostka == 8 and ram_potylice == 0:
                                                $ ram_potylice = 1
                                                $ ram_karty += 1
                                                jump los_ram_speedfight21
                                            else:
                                                jump los_ram_speedfight21


        
    label start_speedfight21:
        show screen luszcz_karty_screen

        if luszcz_hp_now <= 0:
            hide screen ram_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump przegranko_speedfight21
        
        if ram_shp_now <= 0:
            hide screen ram_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump wygranko_speedfight21
        
        if luszcz_mana + luszcz_zrodelko > 10:
            $ luszcz_mana = 10
        else:
            $ luszcz_mana += luszcz_zrodelko

        if ram_mana + ram_zrodelko > 10:
            $ ram_mana = 10
        else:
            $ ram_mana += ram_zrodelko

        if luszcz_tarcza > 0:
            $ luszcz_tarcza -= 1

        label ruch1_speedfight21:
            menu:
                "{b}Twardy jak Skała (4){/b}" if luszcz_skala == 1:
                    if luszcz_mana < 4:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight21
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz1_speedfight21:
                            if luszcz_karty == 4:
                                $ luszcz_skala = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz1_speedfight21
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz1_speedfight21
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz1_speedfight21
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz1_speedfight21
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz1_speedfight21
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz1_speedfight21
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz1_speedfight21
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz1_speedfight21
                                                            else:
                                                                jump los_luszcz1_speedfight21
                        
                        $ luszcz_tarcza = 3
                        $ luszcz_mana -= 4
                        play sound "audio/sfx/shield.mp3"
                        show l_skala
                        hide screen luszcz_karty_screen
                        "{i}Łuszcz użył umięjetności ”Twardy jak Skała”{/i}"
                        hide l_skala
                        jump end_speedfight21

                "{b}Ręce, które leczą (8){/b}" if luszcz_rece == 1:
                    if luszcz_mana < 8:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight21
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz2_speedfight21:
                            if luszcz_karty == 4:
                                $ luszcz_rece = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz2_speedfight21
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz2_speedfight21
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz2_speedfight21
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz2_speedfight21
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz2_speedfight21
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz2_speedfight21
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz2_speedfight21
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz2_speedfight21
                                                            else:
                                                                jump los_luszcz2_speedfight21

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
                        jump end_speedfight21

                "{b}Steeeeal (3){/b}" if luszcz_steeeeal == 1:
                    if luszcz_mana < 3:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight21
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz3_speedfight21:
                            if luszcz_karty == 4:
                                $ luszcz_steeeeal = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz3_speedfight21
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz3_speedfight21
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz3_speedfight21
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz3_speedfight21
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz3_speedfight21
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz3_speedfight21
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz3_speedfight21
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz3_speedfight21
                                                            else:
                                                                jump los_luszcz3_speedfight21

                        if luszcz_mana + ram_mana // 2 <= 10:
                            $ luszcz_mana = luszcz_mana + ram_mana // 2
                        else:
                            $ luszcz_mana = 10
                        
                        $ ram_mana = ram_mana // 2
                        $ luszcz_mana -= 3
                        play sound "audio/sfx/steal.mp3"
                        show l_steeeeal
                        hide screen luszcz_karty_screen
                        "{i}Łuszcz użył umięjetności ”Steeeeal”{/i}"
                        hide l_steeeeal
                        jump end_speedfight21

                "{b}Drill, baby, drill (10){/b}" if luszcz_drill == 1:
                    if luszcz_mana < 10:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight21
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz4_speedfight21:
                            if luszcz_karty == 4:
                                $ luszcz_drill = 2
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz4_speedfight21
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz4_speedfight21
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz4_speedfight21
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz4_speedfight21
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz4_speedfight21
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz4_speedfight21
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz4_speedfight21
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz4_speedfight21
                                                            else:
                                                                jump los_luszcz4_speedfight21

                        $ luszcz_zrodelko += 1
                        $ luszcz_mana -= 10
                        play sound "audio/sfx/drill.mp3"
                        show l_drill
                        hide screen luszcz_karty_screen
                        "{i}Łuszcz użył umięjetności ”Drill, baby, drill”{/i}"
                        hide l_drill
                        jump end_speedfight21

                "{b}Atak wymierzony w stopy (1){/b}" if luszcz_stopy == 1:
                    if luszcz_mana < 1:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight21
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz5_speedfight21:
                            if luszcz_karty == 4:
                                $ luszcz_stopy = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz5_speedfight21
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz5_speedfight21
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz5_speedfight21
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz5_speedfight21
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz5_speedfight21
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz5_speedfight21
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz5_speedfight21
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz5_speedfight21
                                                            else:
                                                                jump los_luszcz5_speedfight21

                        if ram_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_stopy
                            $ luszcz_mana -= 1
                            "{i}*Łuszcz próbował wykonać atak wymierzony w stopy*{/i}"
                            hide l_stopy
                            jump end_speedfight21

                        if ram_kolano == 1 and ram_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ luszcz_hp_now -= 4

                                $ ram_karty -= 1
                                label los_ram10_speedfight21:
                                    if ram_karty == 4:
                                        $ ram_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ram_skala == 0:
                                            $ ram_skala = 1
                                            $ ram_karty += 1
                                            jump los_ram10_speedfight21
                                        else:
                                            if kostka == 2 and ram_steeeeal == 0:
                                                $ ram_steeeeal = 1
                                                $ ram_karty += 1
                                                jump los_ram10_speedfight21
                                            else:
                                                if kostka == 3 and ram_drill == 0:
                                                    $ ram_drill = 1
                                                    $ ram_karty += 1
                                                    jump los_ram10_speedfight21
                                                else:
                                                    if kostka == 4 and ram_rece == 0:
                                                        $ ram_rece = 1
                                                        $ ram_karty += 1
                                                        jump los_ram10_speedfight21
                                                    else:
                                                        if kostka == 5 and ram_stopy == 0:
                                                            $ ram_stopy = 1
                                                            $ ram_karty += 1
                                                            jump los_ram10_speedfight21
                                                        else:
                                                            if kostka == 6 and ram_kolano == 0:
                                                                $ ram_kolano = 1
                                                                $ ram_karty += 1
                                                                jump los_ram10_speedfight21
                                                            else:
                                                                if kostka == 7 and ram_brzuch == 0:
                                                                    $ ram_brzuch = 1
                                                                    $ ram_karty += 1
                                                                    jump los_ram10_speedfight21
                                                                else:
                                                                    if kostka == 8 and ram_potylice == 0:
                                                                        $ ram_potylice = 1
                                                                        $ ram_karty += 1
                                                                        jump los_ram10_speedfight21
                                                                    else:
                                                                        jump los_ram10_speedfight21

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ ram_mana -= 3
                                "{i}*Ram kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_stopy
                                hide p_kolano
                                jump end_speedfight21

                        if ram_stopy == 1 and ram_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ ram_karty -= 1
                                label los_ram11_speedfight21:
                                    if ram_karty == 4:
                                        $ ram_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ram_skala == 0:
                                            $ ram_skala = 1
                                            $ ram_karty += 1
                                            jump los_ram11_speedfight21
                                        else:
                                            if kostka == 2 and ram_steeeeal == 0:
                                                $ ram_steeeeal = 1
                                                $ ram_karty += 1
                                                jump los_ram11_speedfight21
                                            else:
                                                if kostka == 3 and ram_drill == 0:
                                                    $ ram_drill = 1
                                                    $ ram_karty += 1
                                                    jump los_ram11_speedfight21
                                                else:
                                                    if kostka == 4 and ram_rece == 0:
                                                        $ ram_rece = 1
                                                        $ ram_karty += 1
                                                        jump los_ram11_speedfight21
                                                    else:
                                                        if kostka == 5 and ram_stopy == 0:
                                                            $ ram_stopy = 1
                                                            $ ram_karty += 1
                                                            jump los_ram11_speedfight21
                                                        else:
                                                            if kostka == 6 and ram_kolano == 0:
                                                                $ ram_kolano = 1
                                                                $ ram_karty += 1
                                                                jump los_ram11_speedfight21
                                                            else:
                                                                if kostka == 7 and ram_brzuch == 0:
                                                                    $ ram_brzuch = 1
                                                                    $ ram_karty += 1
                                                                    jump los_ram11_speedfight21
                                                                else:
                                                                    if kostka == 8 and ram_potylice == 0:
                                                                        $ ram_potylice = 1
                                                                        $ ram_karty += 1
                                                                        jump los_ram11_speedfight21
                                                                    else:
                                                                        jump los_ram11_speedfight21

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ ram_mana -= 1
                                "{i}*Ram kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_stopy
                                hide p_stopy
                                jump end_speedfight21
                        
                        if ram_brzuch == 1 and ram_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ ram_shp_now -= 1
                                $ ram_karty -= 1
                                label los_ram12_speedfight21:
                                    if ram_karty == 4:
                                        $ ram_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ram_skala == 0:
                                            $ ram_skala = 1
                                            $ ram_karty += 1
                                            jump los_ram12_speedfight21
                                        else:
                                            if kostka == 2 and ram_steeeeal == 0:
                                                $ ram_steeeeal = 1
                                                $ ram_karty += 1
                                                jump los_ram12_speedfight21
                                            else:
                                                if kostka == 3 and ram_drill == 0:
                                                    $ ram_drill = 1
                                                    $ ram_karty += 1
                                                    jump los_ram12_speedfight21
                                                else:
                                                    if kostka == 4 and ram_rece == 0:
                                                        $ ram_rece = 1
                                                        $ ram_karty += 1
                                                        jump los_ram12_speedfight21
                                                    else:
                                                        if kostka == 5 and ram_stopy == 0:
                                                            $ ram_stopy = 1
                                                            $ ram_karty += 1
                                                            jump los_ram12_speedfight21
                                                        else:
                                                            if kostka == 6 and ram_kolano == 0:
                                                                $ ram_kolano = 1
                                                                $ ram_karty += 1
                                                                jump los_ram12_speedfight21
                                                            else:
                                                                if kostka == 7 and ram_brzuch == 0:
                                                                    $ ram_brzuch = 1
                                                                    $ ram_karty += 1
                                                                    jump los_ram12_speedfight21
                                                                else:
                                                                    if kostka == 8 and ram_potylice == 0:
                                                                        $ ram_potylice = 1
                                                                        $ ram_karty += 1
                                                                        jump los_ram12_speedfight21
                                                                    else:
                                                                        jump los_ram12_speedfight21

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ ram_mana -= 5
                                "{i}*Ram kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_stopy
                                hide p_brzuch
                                jump end_speedfight21
                        
                        if ram_potylice == 1 and ram_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ ram_shp_now -= 11
                                $ ram_karty -= 1
                                label los_ram13_speedfight21:
                                    if ram_karty == 4:
                                        $ ram_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ram_skala == 0:
                                            $ ram_skala = 1
                                            $ ram_karty += 1
                                            jump los_ram13_speedfight21
                                        else:
                                            if kostka == 2 and ram_steeeeal == 0:
                                                $ ram_steeeeal = 1
                                                $ ram_karty += 1
                                                jump los_ram13_speedfight21
                                            else:
                                                if kostka == 3 and ram_drill == 0:
                                                    $ ram_drill = 1
                                                    $ ram_karty += 1
                                                    jump los_ram13_speedfight21
                                                else:
                                                    if kostka == 4 and ram_rece == 0:
                                                        $ ram_rece = 1
                                                        $ ram_karty += 1
                                                        jump los_ram13_speedfight21
                                                    else:
                                                        if kostka == 5 and ram_stopy == 0:
                                                            $ ram_stopy = 1
                                                            $ ram_karty += 1
                                                            jump los_ram13_speedfight21
                                                        else:
                                                            if kostka == 6 and ram_kolano == 0:
                                                                $ ram_kolano = 1
                                                                $ ram_karty += 1
                                                                jump los_ram13_speedfight21
                                                            else:
                                                                if kostka == 7 and ram_brzuch == 0:
                                                                    $ ram_brzuch = 1
                                                                    $ ram_karty += 1
                                                                    jump los_ram13_speedfight21
                                                                else:
                                                                    if kostka == 8 and ram_potylice == 0:
                                                                        $ ram_potylice = 1
                                                                        $ ram_karty += 1
                                                                        jump los_ram13_speedfight21
                                                                    else:
                                                                        jump los_ram13_speedfight21

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ ram_mana -= 7
                                "{i}*Ram kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_stopy
                                hide p_potylice
                                jump end_speedfight21
                        
                        play sound "audio/sfx/stopy.mp3"
                        hide screen luszcz_karty_screen
                        show l_stopy
                        $ luszcz_mana -= 1
                        $ ram_shp_now -= 1
                        "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"
                        hide l_stopy
                        jump end_speedfight21

                "{b}Atak wymierzony w kolano (3){/b}" if luszcz_kolano == 1:
                    if luszcz_mana < 3:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight21
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz6_speedfight21:
                            if luszcz_karty == 4:
                                $ luszcz_kolano = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz6_speedfight21
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz6_speedfight21
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz6_speedfight21
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz6_speedfight21
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz6_speedfight21
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz6_speedfight21
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz6_speedfight21
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz6_speedfight21
                                                            else:
                                                                jump los_luszcz6_speedfight21

                        if ram_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_kolano
                            $ luszcz_mana -= 3
                            "{i}*Łuszcz próbował wykonać atak wymierzony w kolano*{/i}"
                            hide l_kolano
                            jump end_speedfight21

                        if ram_brzuch == 1 and ram_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ luszcz_hp_now -= 7
                                $ ram_karty -= 1
                                label los_ram14_speedfight21:
                                    if ram_karty == 4:
                                        $ ram_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ram_skala == 0:
                                            $ ram_skala = 1
                                            $ ram_karty += 1
                                            jump los_ram14_speedfight21
                                        else:
                                            if kostka == 2 and ram_steeeeal == 0:
                                                $ ram_steeeeal = 1
                                                $ ram_karty += 1
                                                jump los_ram14_speedfight21
                                            else:
                                                if kostka == 3 and ram_drill == 0:
                                                    $ ram_drill = 1
                                                    $ ram_karty += 1
                                                    jump los_ram14_speedfight21
                                                else:
                                                    if kostka == 4 and ram_rece == 0:
                                                        $ ram_rece = 1
                                                        $ ram_karty += 1
                                                        jump los_ram14_speedfight21
                                                    else:
                                                        if kostka == 5 and ram_stopy == 0:
                                                            $ ram_stopy = 1
                                                            $ ram_karty += 1
                                                            jump los_ram14_speedfight21
                                                        else:
                                                            if kostka == 6 and ram_kolano == 0:
                                                                $ ram_kolano = 1
                                                                $ ram_karty += 1
                                                                jump los_ram14_speedfight21
                                                            else:
                                                                if kostka == 7 and ram_brzuch == 0:
                                                                    $ ram_brzuch = 1
                                                                    $ ram_karty += 1
                                                                    jump los_ram14_speedfight21
                                                                else:
                                                                    if kostka == 8 and ram_potylice == 0:
                                                                        $ ram_potylice = 1
                                                                        $ ram_karty += 1
                                                                        jump los_ram14_speedfight21
                                                                    else:
                                                                        jump los_ram14_speedfight21

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ ram_mana -= 5
                                "{i}*Ram kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_kolano
                                hide p_brzuch
                                jump end_speedfight21
                        
                        if ram_kolano == 1 and ram_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ ram_karty -= 1
                                label los_ram15_speedfight21:
                                    if ram_karty == 4:
                                        $ ram_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ram_skala == 0:
                                            $ ram_skala = 1
                                            $ ram_karty += 1
                                            jump los_ram15_speedfight21
                                        else:
                                            if kostka == 2 and ram_steeeeal == 0:
                                                $ ram_steeeeal = 1
                                                $ ram_karty += 1
                                                jump los_ram15_speedfight21
                                            else:
                                                if kostka == 3 and ram_drill == 0:
                                                    $ ram_drill = 1
                                                    $ ram_karty += 1
                                                    jump los_ram15_speedfight21
                                                else:
                                                    if kostka == 4 and ram_rece == 0:
                                                        $ ram_rece = 1
                                                        $ ram_karty += 1
                                                        jump los_ram15_speedfight21
                                                    else:
                                                        if kostka == 5 and ram_stopy == 0:
                                                            $ ram_stopy = 1
                                                            $ ram_karty += 1
                                                            jump los_ram15_speedfight21
                                                        else:
                                                            if kostka == 6 and ram_kolano == 0:
                                                                $ ram_kolano = 1
                                                                $ ram_karty += 1
                                                                jump los_ram15_speedfight21
                                                            else:
                                                                if kostka == 7 and ram_brzuch == 0:
                                                                    $ ram_brzuch = 1
                                                                    $ ram_karty += 1
                                                                    jump los_ram15_speedfight21
                                                                else:
                                                                    if kostka == 8 and ram_potylice == 0:
                                                                        $ ram_potylice = 1
                                                                        $ ram_karty += 1
                                                                        jump los_ram15_speedfight21
                                                                    else:
                                                                        jump los_ram15_speedfight21

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ ram_mana -= 3
                                "{i}*Ram kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_kolano
                                hide p_kolano
                                jump end_speedfight21
                        
                        if ram_potylice == 1 and ram_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ ram_shp_now -= 4
                                $ ram_karty -= 1
                                label los_ram16_speedfight21:
                                    if ram_karty == 4:
                                        $ ram_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ram_skala == 0:
                                            $ ram_skala = 1
                                            $ ram_karty += 1
                                            jump los_ram16_speedfight21
                                        else:
                                            if kostka == 2 and ram_steeeeal == 0:
                                                $ ram_steeeeal = 1
                                                $ ram_karty += 1
                                                jump los_ram16_speedfight21
                                            else:
                                                if kostka == 3 and ram_drill == 0:
                                                    $ ram_drill = 1
                                                    $ ram_karty += 1
                                                    jump los_ram16_speedfight21
                                                else:
                                                    if kostka == 4 and ram_rece == 0:
                                                        $ ram_rece = 1
                                                        $ ram_karty += 1
                                                        jump los_ram16_speedfight21
                                                    else:
                                                        if kostka == 5 and ram_stopy == 0:
                                                            $ ram_stopy = 1
                                                            $ ram_karty += 1
                                                            jump los_ram16_speedfight21
                                                        else:
                                                            if kostka == 6 and ram_kolano == 0:
                                                                $ ram_kolano = 1
                                                                $ ram_karty += 1
                                                                jump los_ram16_speedfight21
                                                            else:
                                                                if kostka == 7 and ram_brzuch == 0:
                                                                    $ ram_brzuch = 1
                                                                    $ ram_karty += 1
                                                                    jump los_ram16_speedfight21
                                                                else:
                                                                    if kostka == 8 and ram_potylice == 0:
                                                                        $ ram_potylice = 1
                                                                        $ ram_karty += 1
                                                                        jump los_ram16_speedfight21
                                                                    else:
                                                                        jump los_ram16_speedfight21

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ ram_mana -= 7
                                "{i}*Ram kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_kolano
                                hide p_potylice
                                jump end_speedfight21
                        
                        if ram_stopy == 1 and ram_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ ram_shp_now -= 5
                                $ ram_karty -= 1
                                label los_ram17_speedfight21:
                                    if ram_karty == 4:
                                        $ ram_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ram_skala == 0:
                                            $ ram_skala = 1
                                            $ ram_karty += 1
                                            jump los_ram17_speedfight21
                                        else:
                                            if kostka == 2 and ram_steeeeal == 0:
                                                $ ram_steeeeal = 1
                                                $ ram_karty += 1
                                                jump los_ram17_speedfight21
                                            else:
                                                if kostka == 3 and ram_drill == 0:
                                                    $ ram_drill = 1
                                                    $ ram_karty += 1
                                                    jump los_ram17_speedfight21
                                                else:
                                                    if kostka == 4 and ram_rece == 0:
                                                        $ ram_rece = 1
                                                        $ ram_karty += 1
                                                        jump los_ram17_speedfight21
                                                    else:
                                                        if kostka == 5 and ram_stopy == 0:
                                                            $ ram_stopy = 1
                                                            $ ram_karty += 1
                                                            jump los_ram17_speedfight21
                                                        else:
                                                            if kostka == 6 and ram_kolano == 0:
                                                                $ ram_kolano = 1
                                                                $ ram_karty += 1
                                                                jump los_ram17_speedfight21
                                                            else:
                                                                if kostka == 7 and ram_brzuch == 0:
                                                                    $ ram_brzuch = 1
                                                                    $ ram_karty += 1
                                                                    jump los_ram17_speedfight21
                                                                else:
                                                                    if kostka == 8 and ram_potylice == 0:
                                                                        $ ram_potylice = 1
                                                                        $ ram_karty += 1
                                                                        jump los_ram17_speedfight21
                                                                    else:
                                                                        jump los_ram17_speedfight21

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ ram_mana -= 1
                                "{i}*Ram kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_kolano
                                hide p_stopy
                                jump end_speedfight21
                        
                        play sound "audio/sfx/kolano.mp3"
                        hide screen luszcz_karty_screen
                        show l_kolano
                        $ luszcz_mana -= 3
                        $ ram_shp_now -= 4
                        "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"
                        hide l_kolano
                        jump end_speedfight21

                "{b}Atak wymierzony w brzuch (5){/b}" if luszcz_brzuch == 1:
                    if luszcz_mana < 5:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight21
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz7_speedfight21:
                            if luszcz_karty == 4:
                                $ luszcz_brzuch = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz7_speedfight21
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz7_speedfight21
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz7_speedfight21
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz7_speedfight21
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz7_speedfight21
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz7_speedfight21
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz7_speedfight21
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz7_speedfight21
                                                            else:
                                                                jump los_luszcz7_speedfight21

                        if ram_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_brzuch
                            $ luszcz_mana -= 5
                            "{i}*Łuszcz próbował wykonać atak wymierzony w brzuch*{/i}"
                            hide l_brzuch
                            jump end_speedfight21

                        if ram_potylice == 1 and ram_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ luszcz_hp_now -= 10
                                $ ram_karty -= 1
                                label los_ram18_speedfight21:
                                    if ram_karty == 4:
                                        $ ram_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ram_skala == 0:
                                            $ ram_skala = 1
                                            $ ram_karty += 1
                                            jump los_ram18_speedfight21
                                        else:
                                            if kostka == 2 and ram_steeeeal == 0:
                                                $ ram_steeeeal = 1
                                                $ ram_karty += 1
                                                jump los_ram18_speedfight21
                                            else:
                                                if kostka == 3 and ram_drill == 0:
                                                    $ ram_drill = 1
                                                    $ ram_karty += 1
                                                    jump los_ram18_speedfight21
                                                else:
                                                    if kostka == 4 and ram_rece == 0:
                                                        $ ram_rece = 1
                                                        $ ram_karty += 1
                                                        jump los_ram18_speedfight21
                                                    else:
                                                        if kostka == 5 and ram_stopy == 0:
                                                            $ ram_stopy = 1
                                                            $ ram_karty += 1
                                                            jump los_ram18_speedfight21
                                                        else:
                                                            if kostka == 6 and ram_kolano == 0:
                                                                $ ram_kolano = 1
                                                                $ ram_karty += 1
                                                                jump los_ram18_speedfight21
                                                            else:
                                                                if kostka == 7 and ram_brzuch == 0:
                                                                    $ ram_brzuch = 1
                                                                    $ ram_karty += 1
                                                                    jump los_ram18_speedfight21
                                                                else:
                                                                    if kostka == 8 and ram_potylice == 0:
                                                                        $ ram_potylice = 1
                                                                        $ ram_karty += 1
                                                                        jump los_ram18_speedfight21
                                                                    else:
                                                                        jump los_ram18_speedfight21

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ ram_mana -= 7
                                "{i}*Ram kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_brzuch
                                hide p_potylice
                                jump end_speedfight21

                        if ram_brzuch == 1 and ram_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ ram_karty -= 1
                                label los_ram19_speedfight21:
                                    if ram_karty == 4:
                                        $ ram_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ram_skala == 0:
                                            $ ram_skala = 1
                                            $ ram_karty += 1
                                            jump los_ram19_speedfight21
                                        else:
                                            if kostka == 2 and ram_steeeeal == 0:
                                                $ ram_steeeeal = 1
                                                $ ram_karty += 1
                                                jump los_ram19_speedfight21
                                            else:
                                                if kostka == 3 and ram_drill == 0:
                                                    $ ram_drill = 1
                                                    $ ram_karty += 1
                                                    jump los_ram19_speedfight21
                                                else:
                                                    if kostka == 4 and ram_rece == 0:
                                                        $ ram_rece = 1
                                                        $ ram_karty += 1
                                                        jump los_ram19_speedfight21
                                                    else:
                                                        if kostka == 5 and ram_stopy == 0:
                                                            $ ram_stopy = 1
                                                            $ ram_karty += 1
                                                            jump los_ram19_speedfight21
                                                        else:
                                                            if kostka == 6 and ram_kolano == 0:
                                                                $ ram_kolano = 1
                                                                $ ram_karty += 1
                                                                jump los_ram19_speedfight21
                                                            else:
                                                                if kostka == 7 and ram_brzuch == 0:
                                                                    $ ram_brzuch = 1
                                                                    $ ram_karty += 1
                                                                    jump los_ram19_speedfight21
                                                                else:
                                                                    if kostka == 8 and ram_potylice == 0:
                                                                        $ ram_potylice = 1
                                                                        $ ram_karty += 1
                                                                        jump los_ram19_speedfight21
                                                                    else:
                                                                        jump los_ram19_speedfight21

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ ram_mana -= 5
                                "{i}*Ram kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_brzuch
                                hide p_brzuch
                                jump end_speedfight21
                        
                        if ram_stopy == 1 and ram_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ ram_shp_now -= 7
                                $ ram_karty -= 1
                                label los_ram20_speedfight21:
                                    if ram_karty == 4:
                                        $ ram_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ram_skala == 0:
                                            $ ram_skala = 1
                                            $ ram_karty += 1
                                            jump los_ram20_speedfight21
                                        else:
                                            if kostka == 2 and ram_steeeeal == 0:
                                                $ ram_steeeeal = 1
                                                $ ram_karty += 1
                                                jump los_ram20_speedfight21
                                            else:
                                                if kostka == 3 and ram_drill == 0:
                                                    $ ram_drill = 1
                                                    $ ram_karty += 1
                                                    jump los_ram20_speedfight21
                                                else:
                                                    if kostka == 4 and ram_rece == 0:
                                                        $ ram_rece = 1
                                                        $ ram_karty += 1
                                                        jump los_ram20_speedfight21
                                                    else:
                                                        if kostka == 5 and ram_stopy == 0:
                                                            $ ram_stopy = 1
                                                            $ ram_karty += 1
                                                            jump los_ram20_speedfight21
                                                        else:
                                                            if kostka == 6 and ram_kolano == 0:
                                                                $ ram_kolano = 1
                                                                $ ram_karty += 1
                                                                jump los_ram20_speedfight21
                                                            else:
                                                                if kostka == 7 and ram_brzuch == 0:
                                                                    $ ram_brzuch = 1
                                                                    $ ram_karty += 1
                                                                    jump los_ram20_speedfight21
                                                                else:
                                                                    if kostka == 8 and ram_potylice == 0:
                                                                        $ ram_potylice = 1
                                                                        $ ram_karty += 1
                                                                        jump los_ram20_speedfight21
                                                                    else:
                                                                        jump los_ram20_speedfight21

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ ram_mana -= 1
                                "{i}*Ram kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_brzuch
                                hide p_stopy
                                jump end_speedfight21
                        
                        if ram_kolano == 1 and ram_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ ram_shp_now -= 11
                                $ ram_karty -= 1
                                label los_ram21_speedfight21:
                                    if ram_karty == 4:
                                        $ ram_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ram_skala == 0:
                                            $ ram_skala = 1
                                            $ ram_karty += 1
                                            jump los_ram21_speedfight21
                                        else:
                                            if kostka == 2 and ram_steeeeal == 0:
                                                $ ram_steeeeal = 1
                                                $ ram_karty += 1
                                                jump los_ram21_speedfight21
                                            else:
                                                if kostka == 3 and ram_drill == 0:
                                                    $ ram_drill = 1
                                                    $ ram_karty += 1
                                                    jump los_ram21_speedfight21
                                                else:
                                                    if kostka == 4 and ram_rece == 0:
                                                        $ ram_rece = 1
                                                        $ ram_karty += 1
                                                        jump los_ram21_speedfight21
                                                    else:
                                                        if kostka == 5 and ram_stopy == 0:
                                                            $ ram_stopy = 1
                                                            $ ram_karty += 1
                                                            jump los_ram21_speedfight21
                                                        else:
                                                            if kostka == 6 and ram_kolano == 0:
                                                                $ ram_kolano = 1
                                                                $ ram_karty += 1
                                                                jump los_ram21_speedfight21
                                                            else:
                                                                if kostka == 7 and ram_brzuch == 0:
                                                                    $ ram_brzuch = 1
                                                                    $ ram_karty += 1
                                                                    jump los_ram21_speedfight21
                                                                else:
                                                                    if kostka == 8 and ram_potylice == 0:
                                                                        $ ram_potylice = 1
                                                                        $ ram_karty += 1
                                                                        jump los_ram21_speedfight21
                                                                    else:
                                                                        jump los_ram21_speedfight21

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ ram_mana -= 3
                                "{i}*Ram kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_brzuch
                                hide p_kolano
                                jump end_speedfight21
                        
                        play sound "audio/sfx/brzuch.mp3"
                        hide screen luszcz_karty_screen
                        show l_brzuch
                        $ luszcz_mana -= 5
                        $ ram_shp_now -= 7
                        "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"
                        hide l_brzuch
                        jump end_speedfight21

                "{b}Atak wymierzony w potylicę (7){/b}" if luszcz_potylice == 1:
                    if luszcz_mana < 7:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight21
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz8_speedfight21:
                            if luszcz_karty == 4:
                                $ luszcz_potylice = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz8_speedfight21
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz8_speedfight21
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz8_speedfight21
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz8_speedfight21
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz8_speedfight21
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz8_speedfight21
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz8_speedfight21
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz8_speedfight21
                                                            else:
                                                                jump los_luszcz8_speedfight21
                        
                        if ram_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_potylice
                            $ luszcz_mana -= 7
                            "{i}*Łuszcz próbował wykonać atak wymierzony w potylicę*{/i}"
                            hide l_potylice
                            jump end_speedfight21

                        if ram_stopy == 1 and ram_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ luszcz_hp_now -= 1
                                $ ram_karty -= 1
                                label los_ram22_speedfight21:
                                    if ram_karty == 4:
                                        $ ram_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ram_skala == 0:
                                            $ ram_skala = 1
                                            $ ram_karty += 1
                                            jump los_ram22_speedfight21
                                        else:
                                            if kostka == 2 and ram_steeeeal == 0:
                                                $ ram_steeeeal = 1
                                                $ ram_karty += 1
                                                jump los_ram22_speedfight21
                                            else:
                                                if kostka == 3 and ram_drill == 0:
                                                    $ ram_drill = 1
                                                    $ ram_karty += 1
                                                    jump los_ram22_speedfight21
                                                else:
                                                    if kostka == 4 and ram_rece == 0:
                                                        $ ram_rece = 1
                                                        $ ram_karty += 1
                                                        jump los_ram22_speedfight21
                                                    else:
                                                        if kostka == 5 and ram_stopy == 0:
                                                            $ ram_stopy = 1
                                                            $ ram_karty += 1
                                                            jump los_ram22_speedfight21
                                                        else:
                                                            if kostka == 6 and ram_kolano == 0:
                                                                $ ram_kolano = 1
                                                                $ ram_karty += 1
                                                                jump los_ram22_speedfight21
                                                            else:
                                                                if kostka == 7 and ram_brzuch == 0:
                                                                    $ ram_brzuch = 1
                                                                    $ ram_karty += 1
                                                                    jump los_ram22_speedfight21
                                                                else:
                                                                    if kostka == 8 and ram_potylice == 0:
                                                                        $ ram_potylice = 1
                                                                        $ ram_karty += 1
                                                                        jump los_ram22_speedfight21
                                                                    else:
                                                                        jump los_ram22_speedfight21

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ ram_mana -= 1
                                "{i}*Ram kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_potylice
                                hide p_stopy
                                jump end_speedfight21
                        
                        if ram_potylice == 1 and ram_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ ram_karty -= 1
                                label los_ram23_speedfight21:
                                    if ram_karty == 4:
                                        $ ram_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ram_skala == 0:
                                            $ ram_skala = 1
                                            $ ram_karty += 1
                                            jump los_ram23_speedfight21
                                        else:
                                            if kostka == 2 and ram_steeeeal == 0:
                                                $ ram_steeeeal = 1
                                                $ ram_karty += 1
                                                jump los_ram23_speedfight21
                                            else:
                                                if kostka == 3 and ram_drill == 0:
                                                    $ ram_drill = 1
                                                    $ ram_karty += 1
                                                    jump los_ram23_speedfight21
                                                else:
                                                    if kostka == 4 and ram_rece == 0:
                                                        $ ram_rece = 1
                                                        $ ram_karty += 1
                                                        jump los_ram23_speedfight21
                                                    else:
                                                        if kostka == 5 and ram_stopy == 0:
                                                            $ ram_stopy = 1
                                                            $ ram_karty += 1
                                                            jump los_ram23_speedfight21
                                                        else:
                                                            if kostka == 6 and ram_kolano == 0:
                                                                $ ram_kolano = 1
                                                                $ ram_karty += 1
                                                                jump los_ram23_speedfight21
                                                            else:
                                                                if kostka == 7 and ram_brzuch == 0:
                                                                    $ ram_brzuch = 1
                                                                    $ ram_karty += 1
                                                                    jump los_ram23_speedfight21
                                                                else:
                                                                    if kostka == 8 and ram_potylice == 0:
                                                                        $ ram_potylice = 1
                                                                        $ ram_karty += 1
                                                                        jump los_ram23_speedfight21
                                                                    else:
                                                                        jump los_ram23_speedfight21

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ ram_mana -= 1
                                "{i}*Ram kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_potylice
                                hide p_potylice
                                jump end_speedfight21
                        
                        if ram_kolano == 1 and ram_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ ram_shp_now -= 10
                                $ ram_karty -= 1
                                label los_ram24_speedfight21:
                                    if ram_karty == 4:
                                        $ ram_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ram_skala == 0:
                                            $ ram_skala = 1
                                            $ ram_karty += 1
                                            jump los_ram24_speedfight21
                                        else:
                                            if kostka == 2 and ram_steeeeal == 0:
                                                $ ram_steeeeal = 1
                                                $ ram_karty += 1
                                                jump los_ram24_speedfight21
                                            else:
                                                if kostka == 3 and ram_drill == 0:
                                                    $ ram_drill = 1
                                                    $ ram_karty += 1
                                                    jump los_ram24_speedfight21
                                                else:
                                                    if kostka == 4 and ram_rece == 0:
                                                        $ ram_rece = 1
                                                        $ ram_karty += 1
                                                        jump los_ram24_speedfight21
                                                    else:
                                                        if kostka == 5 and ram_stopy == 0:
                                                            $ ram_stopy = 1
                                                            $ ram_karty += 1
                                                            jump los_ram24_speedfight21
                                                        else:
                                                            if kostka == 6 and ram_kolano == 0:
                                                                $ ram_kolano = 1
                                                                $ ram_karty += 1
                                                                jump los_ram24_speedfight21
                                                            else:
                                                                if kostka == 7 and ram_brzuch == 0:
                                                                    $ ram_brzuch = 1
                                                                    $ ram_karty += 1
                                                                    jump los_ram24_speedfight21
                                                                else:
                                                                    if kostka == 8 and ram_potylice == 0:
                                                                        $ ram_potylice = 1
                                                                        $ ram_karty += 1
                                                                        jump los_ram24_speedfight21
                                                                    else:
                                                                        jump los_ram24_speedfight21

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ ram_mana -= 3
                                "{i}*Ram kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_potylice
                                hide p_kolano
                                jump end_speedfight21
                        
                        if ram_brzuch == 1 and ram_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ ram_shp_now -= 17
                                $ ram_karty -= 1
                                label los_ram25_speedfight21:
                                    if ram_karty == 4:
                                        $ ram_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ram_skala == 0:
                                            $ ram_skala = 1
                                            $ ram_karty += 1
                                            jump los_ram25_speedfight21
                                        else:
                                            if kostka == 2 and ram_steeeeal == 0:
                                                $ ram_steeeeal = 1
                                                $ ram_karty += 1
                                                jump los_ram25_speedfight21
                                            else:
                                                if kostka == 3 and ram_drill == 0:
                                                    $ ram_drill = 1
                                                    $ ram_karty += 1
                                                    jump los_ram25_speedfight21
                                                else:
                                                    if kostka == 4 and ram_rece == 0:
                                                        $ ram_rece = 1
                                                        $ ram_karty += 1
                                                        jump los_ram25_speedfight21
                                                    else:
                                                        if kostka == 5 and ram_stopy == 0:
                                                            $ ram_stopy = 1
                                                            $ ram_karty += 1
                                                            jump los_ram25_speedfight21
                                                        else:
                                                            if kostka == 6 and ram_kolano == 0:
                                                                $ ram_kolano = 1
                                                                $ ram_karty += 1
                                                                jump los_ram25_speedfight21
                                                            else:
                                                                if kostka == 7 and ram_brzuch == 0:
                                                                    $ ram_brzuch = 1
                                                                    $ ram_karty += 1
                                                                    jump los_ram25_speedfight21
                                                                else:
                                                                    if kostka == 8 and ram_potylice == 0:
                                                                        $ ram_potylice = 1
                                                                        $ ram_karty += 1
                                                                        jump los_ram25_speedfight21
                                                                    else:
                                                                        jump los_ram25_speedfight21

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ ram_mana -= 5
                                "{i}*Ram kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_potylice
                                hide p_brzuch
                                jump end_speedfight21
                        
                        play sound "audio/sfx/potylice.mp3"
                        hide screen luszcz_karty_screen
                        show l_potylice
                        $ luszcz_mana -= 7
                        $ ram_shp_now -= 10
                        "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"
                        hide l_potylice
                        jump end_speedfight21

                "{b}Czekaj{/b}":
                    hide screen luszcz_karty_screen
                    jump end_speedfight21

    label end_speedfight21:
        if luszcz_hp_now <= 0:
            hide screen ram_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump przegranko_speedfight21
        
        if ram_shp_now <= 0:
            hide screen ram_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump wygranko_speedfight21
        
        if ram_tarcza > 0:
            $ ram_tarcza -= 1
        
        label ruch2_speedfight21:
            if ram_drill == 1 and ram_mana == 10:
                $ ram_karty -= 1
                label los_ram1_speedfight21:
                    if ram_karty == 4:
                        $ ram_drill = 2
                    else:
                        $ kostka = renpy.random.randint(1, 8)
                        if kostka == 1 and ram_skala == 0:
                            $ ram_skala = 1
                            $ ram_karty += 1
                            jump los_ram1_speedfight21
                        else:
                            if kostka == 2 and ram_steeeeal == 0:
                                $ ram_steeeeal = 1
                                $ ram_karty += 1
                                jump los_ram1_speedfight21
                            else:
                                if kostka == 3 and ram_drill == 0:
                                    $ ram_drill = 1
                                    $ ram_karty += 1
                                    jump los_ram1_speedfight21
                                else:
                                    if kostka == 4 and ram_rece == 0:
                                        $ ram_rece = 1
                                        $ ram_karty += 1
                                        jump los_ram1_speedfight21
                                    else:
                                        if kostka == 5 and ram_stopy == 0:
                                            $ ram_stopy = 1
                                            $ ram_karty += 1
                                            jump los_ram1_speedfight21
                                        else:
                                            if kostka == 6 and ram_kolano == 0:
                                                $ ram_kolano = 1
                                                $ ram_karty += 1
                                                jump los_ram1_speedfight21
                                            else:
                                                if kostka == 7 and ram_brzuch == 0:
                                                    $ ram_brzuch = 1
                                                    $ ram_karty += 1
                                                    jump los_ram1_speedfight21
                                                else:
                                                    if kostka == 8 and ram_potylice == 0:
                                                        $ ram_potylice = 1
                                                        $ ram_karty += 1
                                                        jump los_ram1_speedfight21
                                                    else:
                                                        jump los_ram1_speedfight21
                $ ram_zrodelko += 1
                $ ram_mana -= 10
                play sound "audio/sfx/drill.mp3"
                show p_drill
                "{i}*Ram użyła umięjetności ”Drill, baby, drill”*{/i}"
                hide p_drill
                jump start_speedfight21

            if ram_potylice == 1 and ram_mana >= 7:
                if ram_mana == 10:
                    $ ram_karty -= 1
                    label los_ram67_speedfight21:
                        if ram_karty == 4:
                            $ ram_potylice = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and ram_skala == 0:
                                $ ram_skala = 1
                                $ ram_karty += 1
                                jump los_ram67_speedfight21
                            else:
                                if kostka == 2 and ram_steeeeal == 0:
                                    $ ram_steeeeal = 1
                                    $ ram_karty += 1
                                    jump los_ram67_speedfight21
                                else:
                                    if kostka == 3 and ram_drill == 0:
                                        $ ram_drill = 1
                                        $ ram_karty += 1
                                        jump los_ram67_speedfight21
                                    else:
                                        if kostka == 4 and ram_rece == 0:
                                            $ ram_rece = 1
                                            $ ram_karty += 1
                                            jump los_ram67_speedfight21
                                        else:
                                            if kostka == 5 and ram_stopy == 0:
                                                $ ram_stopy = 1
                                                $ ram_karty += 1
                                                jump los_ram67_speedfight21
                                            else:
                                                if kostka == 6 and ram_kolano == 0:
                                                    $ ram_kolano = 1
                                                    $ ram_karty += 1
                                                    jump los_ram67_speedfight21
                                                else:
                                                    if kostka == 7 and ram_brzuch == 0:
                                                        $ ram_brzuch = 1
                                                        $ ram_karty += 1
                                                        jump los_ram67_speedfight21
                                                    else:
                                                        if kostka == 8 and ram_potylice == 0:
                                                            $ ram_potylice = 1
                                                            $ ram_karty += 1
                                                            jump los_ram67_speedfight21
                                                        else:
                                                            jump los_ram67_speedfight21

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_potylice
                        $ ram_mana -= 7
                        "{i}*Ram próbowała wykonać atak wymierzony w potylicę*{/i}"
                        hide p_potylice
                        jump start_speedfight21

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/potylice.mp3"
                        show p_potylice
                        $ ram_mana -= 7
                        $ luszcz_hp_now -= 10
                        "{i}*Ram wykonuje atak wymierzony w potylicę*{/i}"
                        hide p_potylice

                        jump start_speedfight21
                    else:
                        play sound "audio/sfx/potylice.mp3"
                        show p_potylice
                        $ ram_mana -= 7
                        "{i}*Ram wykonuje atak wymierzony w potylicę*{/i}"
                        show screen luszcz_karty_screen
                        label potylice1_speedfight21:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight21
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz85_speedfight21:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz85_speedfight21
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz85_speedfight21
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz85_speedfight21
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz85_speedfight21
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz85_speedfight21
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz85_speedfight21
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz85_speedfight21
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz85_speedfight21
                                                                            else:
                                                                                jump los_luszcz85_speedfight21

                                        $ ram_shp_now -= 1

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_potylice
                                        jump start_speedfight21
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight21
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz86_speedfight21:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz86_speedfight21
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz86_speedfight21
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz86_speedfight21
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz86_speedfight21
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz86_speedfight21
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz86_speedfight21
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz86_speedfight21
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz86_speedfight21
                                                                            else:
                                                                                jump los_luszcz86_speedfight21

                                        $ luszcz_hp_now -= 10

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_potylice
                                        jump start_speedfight21

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight21
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz87_speedfight21:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz87_speedfight21
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz87_speedfight21
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz87_speedfight21
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz87_speedfight21
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz87_speedfight21
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz87_speedfight21
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz87_speedfight21
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz87_speedfight21
                                                                            else:
                                                                                jump los_luszcz87_speedfight21

                                        $ luszcz_hp_now -= 17
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_potylice
                                        jump start_speedfight21
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight21
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz88_speedfight21:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz88_speedfight21
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz88_speedfight21
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz88_speedfight21
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz88_speedfight21
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz88_speedfight21
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz88_speedfight21
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz88_speedfight21
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz88_speedfight21
                                                                            else:
                                                                                jump los_luszcz88_speedfight21
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_potylice
                                        jump start_speedfight21

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/potylice.mp3"
                                    $ luszcz_hp_now -= 10
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_potylice

                                    jump start_speedfight21
                
                else:
                    if ram_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if ram_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ ram_karty -= 1
                        label los_ram68_speedfight21:
                            if ram_karty == 4:
                                $ ram_potylice = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and ram_skala == 0:
                                    $ ram_skala = 1
                                    $ ram_karty += 1
                                    jump los_ram68_speedfight21
                                else:
                                    if kostka == 2 and ram_steeeeal == 0:
                                        $ ram_steeeeal = 1
                                        $ ram_karty += 1
                                        jump los_ram68_speedfight21
                                    else:
                                        if kostka == 3 and ram_drill == 0:
                                            $ ram_drill = 1
                                            $ ram_karty += 1
                                            jump los_ram68_speedfight21
                                        else:
                                            if kostka == 4 and ram_rece == 0:
                                                $ ram_rece = 1
                                                $ ram_karty += 1
                                                jump los_ram68_speedfight21
                                            else:
                                                if kostka == 5 and ram_stopy == 0:
                                                    $ ram_stopy = 1
                                                    $ ram_karty += 1
                                                    jump los_ram68_speedfight21
                                                else:
                                                    if kostka == 6 and ram_kolano == 0:
                                                        $ ram_kolano = 1
                                                        $ ram_karty += 1
                                                        jump los_ram68_speedfight21
                                                    else:
                                                        if kostka == 7 and ram_brzuch == 0:
                                                            $ ram_brzuch = 1
                                                            $ ram_karty += 1
                                                            jump los_ram68_speedfight21
                                                        else:
                                                            if kostka == 8 and ram_potylice == 0:
                                                                $ ram_potylice = 1
                                                                $ ram_karty += 1
                                                                jump los_ram68_speedfight21
                                                            else:
                                                                jump los_ram68_speedfight21

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_potylice
                            $ ram_mana -= 7
                            "{i}*Ram próbowała wykonać atak wymierzony w potylicę*{/i}"
                            hide p_potylice
                            jump start_speedfight21

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/potylice.mp3"
                            show p_potylice
                            $ ram_mana -= 7
                            $ luszcz_hp_now -= 10
                            "{i}*Ram wykonuje atak wymierzony w potylicę*{/i}"
                            hide p_potylice

                            jump start_speedfight21
                        else:
                            play sound "audio/sfx/potylice.mp3"
                            show p_potylice
                            $ ram_mana -= 7
                            "{i}*Ram wykonuje atak wymierzony w potylicę*{/i}"
                            show screen luszcz_karty_screen
                            label potylice2_speedfight21:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight21
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz95_speedfight21:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz95_speedfight21
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz95_speedfight21
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz95_speedfight21
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz95_speedfight21
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz95_speedfight21
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz95_speedfight21
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz95_speedfight21
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz95_speedfight21
                                                                                else:
                                                                                    jump los_luszcz95_speedfight21

                                            $ ram_shp_now -= 1

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_potylice
                                            jump start_speedfight21
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight21
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz96_speedfight21:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz96_speedfight21
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz96_speedfight21
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz96_speedfight21
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz96_speedfight21
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz96_speedfight21
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz96_speedfight21
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz96_speedfight21
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz96_speedfight21
                                                                                else:
                                                                                    jump los_luszcz96_speedfight21

                                            $ luszcz_hp_now -= 10

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_potylice
                                            jump start_speedfight21

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight21
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz97_speedfight21:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz97_speedfight21
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz97_speedfight21
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz97_speedfight21
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz97_speedfight21
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz97_speedfight21
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz97_speedfight21
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz97_speedfight21
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz97_speedfight21
                                                                                else:
                                                                                    jump los_luszcz97_speedfight21

                                            $ luszcz_hp_now -= 17
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_potylice
                                            jump start_speedfight21
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight21
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz98_speedfight21:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz98_speedfight21
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz98_speedfight21
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz98_speedfight21
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz98_speedfight21
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz98_speedfight21
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz98_speedfight21
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz98_speedfight21
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz98_speedfight21
                                                                                else:
                                                                                    jump los_luszcz98_speedfight21
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_potylice
                                            jump start_speedfight21

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/potylice.mp3"
                                        $ luszcz_hp_now -= 10
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_potylice

                                        jump start_speedfight21

            if ram_brzuch == 1 and ram_mana >= 5:
                if ram_mana == 10:
                    $ ram_karty -= 1
                    label los_ram31_speedfight21:
                        if ram_karty == 4:
                            $ ram_brzuch = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and ram_skala == 0:
                                $ ram_skala = 1
                                $ ram_karty += 1
                                jump los_ram31_speedfight21
                            else:
                                if kostka == 2 and ram_steeeeal == 0:
                                    $ ram_steeeeal = 1
                                    $ ram_karty += 1
                                    jump los_ram31_speedfight21
                                else:
                                    if kostka == 3 and ram_drill == 0:
                                        $ ram_drill = 1
                                        $ ram_karty += 1
                                        jump los_ram31_speedfight21
                                    else:
                                        if kostka == 4 and ram_rece == 0:
                                            $ ram_rece = 1
                                            $ ram_karty += 1
                                            jump los_ram31_speedfight21
                                        else:
                                            if kostka == 5 and ram_stopy == 0:
                                                $ ram_stopy = 1
                                                $ ram_karty += 1
                                                jump los_ram31_speedfight21
                                            else:
                                                if kostka == 6 and ram_kolano == 0:
                                                    $ ram_kolano = 1
                                                    $ ram_karty += 1
                                                    jump los_ram31_speedfight21
                                                else:
                                                    if kostka == 7 and ram_brzuch == 0:
                                                        $ ram_brzuch = 1
                                                        $ ram_karty += 1
                                                        jump los_ram31_speedfight21
                                                    else:
                                                        if kostka == 8 and ram_potylice == 0:
                                                            $ ram_potylice = 1
                                                            $ ram_karty += 1
                                                            jump los_ram31_speedfight21
                                                        else:
                                                            jump los_ram31_speedfight21

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_brzuch
                        $ ram_mana -= 5
                        "{i}*Ram próbowała wykonać atak wymierzony w brzuch*{/i}"
                        hide p_brzuch
                        jump start_speedfight21

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/brzuch.mp3"
                        show p_brzuch
                        $ ram_mana -= 5
                        $ luszcz_hp_now -= 7
                        "{i}*Ram wykonuje atak wymierzony w brzuch*{/i}"
                        hide p_brzuch

                        jump start_speedfight21
                    else:
                        play sound "audio/sfx/brzuch.mp3"
                        show p_brzuch
                        $ ram_mana -= 5
                        "{i}*Ram wykonuje atak wymierzony w brzuch*{/i}"
                        show screen luszcz_karty_screen
                        label brzuch1_speedfight21:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight21
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz41_speedfight21:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz41_speedfight21
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz41_speedfight21
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz41_speedfight21
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz41_speedfight21
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz41_speedfight21
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz41_speedfight21
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz41_speedfight21
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz41_speedfight21
                                                                            else:
                                                                                jump los_luszcz41_speedfight21

                                        $ luszcz_hp_now -= 7

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_brzuch
                                        jump start_speedfight21
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight21
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz42_speedfight21:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz42_speedfight21
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz42_speedfight21
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz42_speedfight21
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz42_speedfight21
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz42_speedfight21
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz42_speedfight21
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz42_speedfight21
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz42_speedfight21
                                                                            else:
                                                                                jump los_luszcz42_speedfight21

                                        $ luszcz_hp_now -= 11

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_brzuch
                                        jump start_speedfight21

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight21
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz43_speedfight21:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz43_speedfight21
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz43_speedfight21
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz43_speedfight21
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz43_speedfight21
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz43_speedfight21
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz43_speedfight21
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz43_speedfight21
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz43_speedfight21
                                                                            else:
                                                                                jump los_luszcz43_speedfight21
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_brzuch
                                        jump start_speedfight21
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight21
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz44_speedfight21:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz44_speedfight21
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz44_speedfight21
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz44_speedfight21
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz44_speedfight21
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz44_speedfight21
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz44_speedfight21
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz44_speedfight21
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz44_speedfight21
                                                                            else:
                                                                                jump los_luszcz44_speedfight21

                                        $ ram_shp_now -= 10
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_brzuch
                                        jump start_speedfight21

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/brzuch.mp3"
                                    $ luszcz_hp_now -= 7
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_brzuch

                                    jump start_speedfight21
                
                else:
                    if ram_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if ram_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ ram_karty -= 1
                        label los_ram32_speedfight21:
                            if ram_karty == 4:
                                $ ram_brzuch = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and ram_skala == 0:
                                    $ ram_skala = 1
                                    $ ram_karty += 1
                                    jump los_ram32_speedfight21
                                else:
                                    if kostka == 2 and ram_steeeeal == 0:
                                        $ ram_steeeeal = 1
                                        $ ram_karty += 1
                                        jump los_ram32_speedfight21
                                    else:
                                        if kostka == 3 and ram_drill == 0:
                                            $ ram_drill = 1
                                            $ ram_karty += 1
                                            jump los_ram32_speedfight21
                                        else:
                                            if kostka == 4 and ram_rece == 0:
                                                $ ram_rece = 1
                                                $ ram_karty += 1
                                                jump los_ram32_speedfight21
                                            else:
                                                if kostka == 5 and ram_stopy == 0:
                                                    $ ram_stopy = 1
                                                    $ ram_karty += 1
                                                    jump los_ram32_speedfight21
                                                else:
                                                    if kostka == 6 and ram_kolano == 0:
                                                        $ ram_kolano = 1
                                                        $ ram_karty += 1
                                                        jump los_ram32_speedfight21
                                                    else:
                                                        if kostka == 7 and ram_brzuch == 0:
                                                            $ ram_brzuch = 1
                                                            $ ram_karty += 1
                                                            jump los_ram32_speedfight21
                                                        else:
                                                            if kostka == 8 and ram_potylice == 0:
                                                                $ ram_potylice = 1
                                                                $ ram_karty += 1
                                                                jump los_ram32_speedfight21
                                                            else:
                                                                jump los_ram32_speedfight21

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_brzuch
                            $ ram_mana -= 5
                            "{i}*Ram próbowała wykonać atak wymierzony w brzuch*{/i}"
                            hide p_brzuch
                            jump start_speedfight21

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/brzuch.mp3"
                            show p_brzuch
                            $ ram_mana -= 5
                            $ luszcz_hp_now -= 7
                            "{i}*Ram wykonuje atak wymierzony w brzuch*{/i}"
                            hide p_brzuch

                            jump start_speedfight21
                        else:
                            play sound "audio/sfx/brzuch.mp3"
                            show p_brzuch
                            $ ram_mana -= 5
                            "{i}*Ram wykonuje atak wymierzony w brzuch*{/i}"
                            show screen luszcz_karty_screen
                            label brzuch2_speedfight21:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight21
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz51_speedfight21:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz51_speedfight21
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz51_speedfight21
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz51_speedfight21
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz51_speedfight21
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz51_speedfight21
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz51_speedfight21
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz51_speedfight21
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz51_speedfight21
                                                                                else:
                                                                                    jump los_luszcz51_speedfight21

                                            $ luszcz_hp_now -= 7

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_brzuch
                                            jump start_speedfight21
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight21
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz52_speedfight21:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz52_speedfight21
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz52_speedfight21
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz52_speedfight21
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz52_speedfight21
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz52_speedfight21
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz52_speedfight21
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz52_speedfight21
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz52_speedfight21
                                                                                else:
                                                                                    jump los_luszcz52_speedfight21

                                            $ luszcz_hp_now -= 11

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_brzuch
                                            jump start_speedfight21

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight21
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz53_speedfight21:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz53_speedfight21
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz53_speedfight21
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz53_speedfight21
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz53_speedfight21
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz53_speedfight21
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz53_speedfight21
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz53_speedfight21
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz53_speedfight21
                                                                                else:
                                                                                    jump los_luszcz53_speedfight21
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_brzuch
                                            jump start_speedfight21
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight21
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz54_speedfight21:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz54_speedfight21
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz54_speedfight21
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz54_speedfight21
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz54_speedfight21
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz54_speedfight21
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz54_speedfight21
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz54_speedfight21
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz54_speedfight21
                                                                                else:
                                                                                    jump los_luszcz54_speedfight21

                                            $ ram_shp_now -= 10
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_brzuch
                                            jump start_speedfight21

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/brzuch.mp3"
                                        $ luszcz_hp_now -= 7
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_brzuch

                                        jump start_speedfight21

            if ram_rece == 1 and ram_mana >= 8 and ram_shp_now + 6 <= ram_shp:
                if ram_mana == 10:
                    $ ram_karty -= 1
                    label los_ram6_speedfight21:
                        if ram_karty == 4:
                            $ ram_rece = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and ram_skala == 0:
                                $ ram_skala = 1
                                $ ram_karty += 1
                                jump los_ram6_speedfight21
                            else:
                                if kostka == 2 and ram_steeeeal == 0:
                                    $ ram_steeeeal = 1
                                    $ ram_karty += 1
                                    jump los_ram6_speedfight21
                                else:
                                    if kostka == 3 and ram_drill == 0:
                                        $ ram_drill = 1
                                        $ ram_karty += 1
                                        jump los_ram6_speedfight21
                                    else:
                                        if kostka == 4 and ram_rece == 0:
                                            $ ram_rece = 1
                                            $ ram_karty += 1
                                            jump los_ram6_speedfight21
                                        else:
                                            if kostka == 5 and ram_stopy == 0:
                                                $ ram_stopy = 1
                                                $ ram_karty += 1
                                                jump los_ram6_speedfight21
                                            else:
                                                if kostka == 6 and ram_kolano == 0:
                                                    $ ram_kolano = 1
                                                    $ ram_karty += 1
                                                    jump los_ram6_speedfight21
                                                else:
                                                    if kostka == 7 and ram_brzuch == 0:
                                                        $ ram_brzuch = 1
                                                        $ ram_karty += 1
                                                        jump los_ram6_speedfight21
                                                    else:
                                                        if kostka == 8 and ram_potylice == 0:
                                                            $ ram_potylice = 1
                                                            $ ram_karty += 1
                                                            jump los_ram6_speedfight21
                                                        else:
                                                            jump los_ram6_speedfight21

                    if ram_shp_now + 4 > ram_shp:
                        $ ram_shp_now = ram_shp
                    else:
                        $ ram_shp_now += 4
                    $ ram_mana -= 8
                    play sound "audio/sfx/heal.mp3"
                    show p_rece
                    "{i}*Ram użyła umięjetności ”Ręce, które leczą”*{/i}"
                    hide p_rece
                    jump start_speedfight21
                
                else:
                    if ram_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if ram_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ ram_karty -= 1
                        label los_ram7_speedfight21:
                            if ram_karty == 4:
                                $ ram_rece = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and ram_skala == 0:
                                    $ ram_skala = 1
                                    $ ram_karty += 1
                                    jump los_ram7_speedfight21
                                else:
                                    if kostka == 2 and ram_steeeeal == 0:
                                        $ ram_steeeeal = 1
                                        $ ram_karty += 1
                                        jump los_ram7_speedfight21
                                    else:
                                        if kostka == 3 and ram_drill == 0:
                                            $ ram_drill = 1
                                            $ ram_karty += 1
                                            jump los_ram7_speedfight21
                                        else:
                                            if kostka == 4 and ram_rece == 0:
                                                $ ram_rece = 1
                                                $ ram_karty += 1
                                                jump los_ram7_speedfight21
                                            else:
                                                if kostka == 5 and ram_stopy == 0:
                                                    $ ram_stopy = 1
                                                    $ ram_karty += 1
                                                    jump los_ram7_speedfight21
                                                else:
                                                    if kostka == 6 and ram_kolano == 0:
                                                        $ ram_kolano = 1
                                                        $ ram_karty += 1
                                                        jump los_ram7_speedfight21
                                                    else:
                                                        if kostka == 7 and ram_brzuch == 0:
                                                            $ ram_brzuch = 1
                                                            $ ram_karty += 1
                                                            jump los_ram7_speedfight21
                                                        else:
                                                            if kostka == 8 and ram_potylice == 0:
                                                                $ ram_potylice = 1
                                                                $ ram_karty += 1
                                                                jump los_ram7_speedfight21
                                                            else:
                                                                jump los_ram7_speedfight21
                        if ram_shp_now + 4 > ram_shp:
                            $ ram_shp_now = ram_shp
                        else:
                            $ ram_shp_now += 4
                        $ ram_mana -= 8
                        play sound "audio/sfx/heal.mp3"
                        show p_rece
                        "{i}*Ram użyła umięjetności ”Ręce, które leczą”*{/i}"
                        hide p_rece
                        jump start_speedfight21

            if ram_kolano == 1 and ram_mana >= 3:
                if ram_mana == 10:
                    $ ram_karty -= 1
                    label los_ram26_speedfight21:
                        if ram_karty == 4:
                            $ ram_kolano = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and ram_skala == 0:
                                $ ram_skala = 1
                                $ ram_karty += 1
                                jump los_ram26_speedfight21
                            else:
                                if kostka == 2 and ram_steeeeal == 0:
                                    $ ram_steeeeal = 1
                                    $ ram_karty += 1
                                    jump los_ram26_speedfight21
                                else:
                                    if kostka == 3 and ram_drill == 0:
                                        $ ram_drill = 1
                                        $ ram_karty += 1
                                        jump los_ram26_speedfight21
                                    else:
                                        if kostka == 4 and ram_rece == 0:
                                            $ ram_rece = 1
                                            $ ram_karty += 1
                                            jump los_ram26_speedfight21
                                        else:
                                            if kostka == 5 and ram_stopy == 0:
                                                $ ram_stopy = 1
                                                $ ram_karty += 1
                                                jump los_ram26_speedfight21
                                            else:
                                                if kostka == 6 and ram_kolano == 0:
                                                    $ ram_kolano = 1
                                                    $ ram_karty += 1
                                                    jump los_ram26_speedfight21
                                                else:
                                                    if kostka == 7 and ram_brzuch == 0:
                                                        $ ram_brzuch = 1
                                                        $ ram_karty += 1
                                                        jump los_ram26_speedfight21
                                                    else:
                                                        if kostka == 8 and ram_potylice == 0:
                                                            $ ram_potylice = 1
                                                            $ ram_karty += 1
                                                            jump los_ram26_speedfight21
                                                        else:
                                                            jump los_ram26_speedfight21

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_kolano
                        $ ram_mana -= 3
                        "{i}*Ram próbowała wykonać atak wymierzony w kolano*{/i}"
                        hide p_kolano
                        jump start_speedfight21

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/kolano.mp3"
                        show p_kolano
                        $ ram_mana -= 3
                        $ luszcz_hp_now -= 4
                        "{i}*Ram wykonuje atak wymierzony w kolano*{/i}"
                        hide p_kolano

                        jump start_speedfight21
                    else:
                        play sound "audio/sfx/kolano.mp3"
                        show p_kolano
                        $ ram_mana -= 3
                        "{i}*Ram wykonuje atak wymierzony w kolano*{/i}"
                        show screen luszcz_karty_screen
                        label kolano1_speedfight21:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight21
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz103_speedfight21:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz103_speedfight21
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz103_speedfight21
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz103_speedfight21
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz103_speedfight21
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz103_speedfight21
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz103_speedfight21
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz103_speedfight21
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz103_speedfight21
                                                                            else:
                                                                                jump los_luszcz103_speedfight21

                                        $ luszcz_hp_now -= 5

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_kolano
                                        jump start_speedfight21
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight21
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz104_speedfight21:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz104_speedfight21
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz104_speedfight21
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz104_speedfight21
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz104_speedfight21
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz104_speedfight21
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz104_speedfight21
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz104_speedfight21
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz104_speedfight21
                                                                            else:
                                                                                jump los_luszcz104_speedfight21

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_kolano
                                        jump start_speedfight21

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight21
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz105_speedfight21:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz105_speedfight21
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz105_speedfight21
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz105_speedfight21
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz105_speedfight21
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz105_speedfight21
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz105_speedfight21
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz105_speedfight21
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz105_speedfight21
                                                                            else:
                                                                                jump los_luszcz105_speedfight21

                                        $ ram_shp_now -= 7
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_kolano
                                        jump start_speedfight21
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight21
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz106_speedfight21:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz106_speedfight21
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz106_speedfight21
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz106_speedfight21
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz106_speedfight21
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz106_speedfight21
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz106_speedfight21
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz106_speedfight21
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz106_speedfight21
                                                                            else:
                                                                                jump los_luszcz106_speedfight21

                                        $ luszcz_hp_now -= 4
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_kolano
                                        jump start_speedfight21

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/kolano.mp3"
                                    $ luszcz_hp_now -= 4
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_kolano

                                    jump start_speedfight21
                
                else:
                    if ram_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if ram_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ ram_karty -= 1
                        label los_ram27_speedfight21:
                            if ram_karty == 4:
                                $ ram_kolano = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and ram_skala == 0:
                                    $ ram_skala = 1
                                    $ ram_karty += 1
                                    jump los_ram27_speedfight21
                                else:
                                    if kostka == 2 and ram_steeeeal == 0:
                                        $ ram_steeeeal = 1
                                        $ ram_karty += 1
                                        jump los_ram27_speedfight21
                                    else:
                                        if kostka == 3 and ram_drill == 0:
                                            $ ram_drill = 1
                                            $ ram_karty += 1
                                            jump los_ram27_speedfight21
                                        else:
                                            if kostka == 4 and ram_rece == 0:
                                                $ ram_rece = 1
                                                $ ram_karty += 1
                                                jump los_ram27_speedfight21
                                            else:
                                                if kostka == 5 and ram_stopy == 0:
                                                    $ ram_stopy = 1
                                                    $ ram_karty += 1
                                                    jump los_ram27_speedfight21
                                                else:
                                                    if kostka == 6 and ram_kolano == 0:
                                                        $ ram_kolano = 1
                                                        $ ram_karty += 1
                                                        jump los_ram27_speedfight21
                                                    else:
                                                        if kostka == 7 and ram_brzuch == 0:
                                                            $ ram_brzuch = 1
                                                            $ ram_karty += 1
                                                            jump los_ram27_speedfight21
                                                        else:
                                                            if kostka == 8 and ram_potylice == 0:
                                                                $ ram_potylice = 1
                                                                $ ram_karty += 1
                                                                jump los_ram27_speedfight21
                                                            else:
                                                                jump los_ram27_speedfight21

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_kolano
                            $ ram_mana -= 3
                            "{i}*Ram próbowała wykonać atak wymierzony w kolano*{/i}"
                            hide p_kolano
                            jump start_speedfight21

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/kolano.mp3"
                            show p_kolano
                            $ ram_mana -= 3
                            $ luszcz_hp_now -= 4
                            "{i}*Ram wykonuje atak wymierzony w kolano*{/i}"
                            hide p_kolano

                            jump start_speedfight21
                        else:
                            play sound "audio/sfx/kolano.mp3"
                            show p_kolano
                            $ ram_mana -= 3
                            "{i}*Ram wykonuje atak wymierzony w kolano*{/i}"
                            show screen luszcz_karty_screen
                            label kolano2_speedfight21:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight21
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz30_speedfight21:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz30_speedfight21
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz30_speedfight21
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz30_speedfight21
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz30_speedfight21
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz30_speedfight21
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz30_speedfight21
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz30_speedfight21
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz30_speedfight21
                                                                                else:
                                                                                    jump los_luszcz30_speedfight21

                                            $ luszcz_hp_now -= 5

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_kolano
                                            jump start_speedfight21
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight21
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz31_speedfight21:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz31_speedfight21
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz31_speedfight21
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz31_speedfight21
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz31_speedfight21
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz31_speedfight21
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz31_speedfight21
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz31_speedfight21
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz31_speedfight21
                                                                                else:
                                                                                    jump los_luszcz31_speedfight21

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_kolano
                                            jump start_speedfight21

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight21
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz32_speedfight21:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz32_speedfight21
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz32_speedfight21
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz32_speedfight21
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz32_speedfight21
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz32_speedfight21
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz32_speedfight21
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz32_speedfight21
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz32_speedfight21
                                                                                else:
                                                                                    jump los_luszcz32_speedfight21

                                            $ ram_shp_now -= 7
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_kolano
                                            jump start_speedfight21
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight21
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz33_speedfight21:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz33_speedfight21
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz33_speedfight21
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz33_speedfight21
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz33_speedfight21
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz33_speedfight21
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz33_speedfight21
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz33_speedfight21
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz33_speedfight21
                                                                                else:
                                                                                    jump los_luszcz33_speedfight21

                                            $ luszcz_hp_now -= 4
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_kolano
                                            jump start_speedfight21

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/kolano.mp3"
                                        $ luszcz_hp_now -= 4
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_kolano

                                        jump start_speedfight21

            if ram_steeeeal == 1 and ram_mana >= 3 and luszcz_mana >= 2:
                if ram_mana == 10:
                    $ ram_karty -= 1
                    label los_ram4_speedfight21:
                        if ram_karty == 4:
                            $ ram_steeeeal = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and ram_skala == 0:
                                $ ram_skala = 1
                                $ ram_karty += 1
                                jump los_ram4_speedfight21
                            else:
                                if kostka == 2 and ram_steeeeal == 0:
                                    $ ram_steeeeal = 1
                                    $ ram_karty += 1
                                    jump los_ram4_speedfight21
                                else:
                                    if kostka == 3 and ram_drill == 0:
                                        $ ram_drill = 1
                                        $ ram_karty += 1
                                        jump los_ram4_speedfight21
                                    else:
                                        if kostka == 4 and ram_rece == 0:
                                            $ ram_rece = 1
                                            $ ram_karty += 1
                                            jump los_ram4_speedfight21
                                        else:
                                            if kostka == 5 and ram_stopy == 0:
                                                $ ram_stopy = 1
                                                $ ram_karty += 1
                                                jump los_ram4_speedfight21
                                            else:
                                                if kostka == 6 and ram_kolano == 0:
                                                    $ ram_kolano = 1
                                                    $ ram_karty += 1
                                                    jump los_ram4_speedfight21
                                                else:
                                                    if kostka == 7 and ram_brzuch == 0:
                                                        $ ram_brzuch = 1
                                                        $ ram_karty += 1
                                                        jump los_ram4_speedfight21
                                                    else:
                                                        if kostka == 8 and ram_potylice == 0:
                                                            $ ram_potylice = 1
                                                            $ ram_karty += 1
                                                            jump los_ram4_speedfight21
                                                        else:
                                                            jump los_ram4_speedfight21

                    if ram_mana + luszcz_mana // 2 <= 10:
                        $ ram_mana = ram_mana + luszcz_mana // 2
                    else:
                        $ ram_mana = 10
                    
                    $ luszcz_mana = luszcz_mana // 2
                    $ ram_mana -= 3
                    play sound "audio/sfx/steal.mp3"
                    show p_steeeeal
                    "{i}*Ram użyła umięjetności ”Steeeeal”*{/i}"
                    hide p_steeeeal
                    jump start_speedfight21
                
                else:
                    if ram_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if ram_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ ram_karty -= 1
                        label los_ram5_speedfight21:
                            if ram_karty == 4:
                                $ ram_steeeeal = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and ram_skala == 0:
                                    $ ram_skala = 1
                                    $ ram_karty += 1
                                    jump los_ram5_speedfight21
                                else:
                                    if kostka == 2 and ram_steeeeal == 0:
                                        $ ram_steeeeal = 1
                                        $ ram_karty += 1
                                        jump los_ram5_speedfight21
                                    else:
                                        if kostka == 3 and ram_drill == 0:
                                            $ ram_drill = 1
                                            $ ram_karty += 1
                                            jump los_ram5_speedfight21
                                        else:
                                            if kostka == 4 and ram_rece == 0:
                                                $ ram_rece = 1
                                                $ ram_karty += 1
                                                jump los_ram5_speedfight21
                                            else:
                                                if kostka == 5 and ram_stopy == 0:
                                                    $ ram_stopy = 1
                                                    $ ram_karty += 1
                                                    jump los_ram5_speedfight21
                                                else:
                                                    if kostka == 6 and ram_kolano == 0:
                                                        $ ram_kolano = 1
                                                        $ ram_karty += 1
                                                        jump los_ram5_speedfight21
                                                    else:
                                                        if kostka == 7 and ram_brzuch == 0:
                                                            $ ram_brzuch = 1
                                                            $ ram_karty += 1
                                                            jump los_ram5_speedfight21
                                                        else:
                                                            if kostka == 8 and ram_potylice == 0:
                                                                $ ram_potylice = 1
                                                                $ ram_karty += 1
                                                                jump los_ram5_speedfight21
                                                            else:
                                                                jump los_ram5_speedfight21
                        if ram_mana + luszcz_mana // 2 <= 10:
                            $ ram_mana = ram_mana + luszcz_mana // 2
                        else:
                            $ ram_mana = 10
                        
                        $ luszcz_mana = luszcz_mana // 2
                        $ ram_mana -= 3
                        play sound "audio/sfx/steal.mp3"
                        show p_steeeeal
                        "{i}*Ram użyła umięjetności ”Steeeeal”*{/i}"
                        hide p_steeeeal
                        jump start_speedfight21
            
            if ram_stopy == 1 and ram_mana >= 1:
                if ram_mana == 10:
                    $ ram_karty -= 1
                    label los_ram8_speedfight21:
                        if ram_karty == 4:
                            $ ram_stopy = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and ram_skala == 0:
                                $ ram_skala = 1
                                $ ram_karty += 1
                                jump los_ram8_speedfight21
                            else:
                                if kostka == 2 and ram_steeeeal == 0:
                                    $ ram_steeeeal = 1
                                    $ ram_karty += 1
                                    jump los_ram8_speedfight21
                                else:
                                    if kostka == 3 and ram_drill == 0:
                                        $ ram_drill = 1
                                        $ ram_karty += 1
                                        jump los_ram8_speedfight21
                                    else:
                                        if kostka == 4 and ram_rece == 0:
                                            $ ram_rece = 1
                                            $ ram_karty += 1
                                            jump los_ram8_speedfight21
                                        else:
                                            if kostka == 5 and ram_stopy == 0:
                                                $ ram_stopy = 1
                                                $ ram_karty += 1
                                                jump los_ram8_speedfight21
                                            else:
                                                if kostka == 6 and ram_kolano == 0:
                                                    $ ram_kolano = 1
                                                    $ ram_karty += 1
                                                    jump los_ram8_speedfight21
                                                else:
                                                    if kostka == 7 and ram_brzuch == 0:
                                                        $ ram_brzuch = 1
                                                        $ ram_karty += 1
                                                        jump los_ram8_speedfight21
                                                    else:
                                                        if kostka == 8 and ram_potylice == 0:
                                                            $ ram_potylice = 1
                                                            $ ram_karty += 1
                                                            jump los_ram8_speedfight21
                                                        else:
                                                            jump los_ram8_speedfight21

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_stopy
                        $ ram_mana -= 1
                        "{i}*Ram próbowała wykonać atak wymierzony w stopy*{/i}"
                        hide p_stopy
                        jump start_speedfight21

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/stopy.mp3"
                        show p_stopy
                        $ ram_mana -= 1
                        $ luszcz_hp_now -= 1
                        "{i}*Ram wykonuje atak wymierzony w stopy*{/i}"
                        hide p_stopy

                        jump start_speedfight21
                    else:
                        play sound "audio/sfx/stopy.mp3"
                        show p_stopy
                        $ ram_mana -= 1
                        "{i}*Ram wykonuje atak wymierzony w stopy*{/i}"
                        show screen luszcz_karty_screen
                        label stopy1_speedfight21:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight21
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz9_speedfight21:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz9_speedfight21
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz9_speedfight21
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz9_speedfight21
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz9_speedfight21
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz9_speedfight21
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz9_speedfight21
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz9_speedfight21
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz9_speedfight21
                                                                            else:
                                                                                jump los_luszcz9_speedfight21

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_stopy
                                        jump start_speedfight21
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight21
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz10_speedfight21:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz10_speedfight21
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz10_speedfight21
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz10_speedfight21
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz10_speedfight21
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz10_speedfight21
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz10_speedfight21
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz10_speedfight21
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz10_speedfight21
                                                                            else:
                                                                                jump los_luszcz10_speedfight21

                                        $ ram_shp_now -= 4

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_stopy
                                        jump start_speedfight21

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight21
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz11_speedfight21:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz11_speedfight21
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz11_speedfight21
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz11_speedfight21
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz11_speedfight21
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz11_speedfight21
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz11_speedfight21
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz11_speedfight21
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz11_speedfight21
                                                                            else:
                                                                                jump los_luszcz11_speedfight21

                                        $ luszcz_hp_now -= 1
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_stopy
                                        jump start_speedfight21
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight21
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz12_speedfight21:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz12_speedfight21
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz12_speedfight21
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz12_speedfight21
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz12_speedfight21
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz12_speedfight21
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz12_speedfight21
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz12_speedfight21
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz12_speedfight21
                                                                            else:
                                                                                jump los_luszcz12_speedfight21

                                        $ luszcz_hp_now -= 11
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_stopy
                                        jump start_speedfight21

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/stopy.mp3"
                                    $ luszcz_hp_now -= 1
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_stopy

                                    jump start_speedfight21
                
                else:
                    if ram_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if ram_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ ram_karty -= 1
                        label los_ram9_speedfight21:
                            if ram_karty == 4:
                                $ ram_stopy = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and ram_skala == 0:
                                    $ ram_skala = 1
                                    $ ram_karty += 1
                                    jump los_ram9_speedfight21
                                else:
                                    if kostka == 2 and ram_steeeeal == 0:
                                        $ ram_steeeeal = 1
                                        $ ram_karty += 1
                                        jump los_ram9_speedfight21
                                    else:
                                        if kostka == 3 and ram_drill == 0:
                                            $ ram_drill = 1
                                            $ ram_karty += 1
                                            jump los_ram9_speedfight21
                                        else:
                                            if kostka == 4 and ram_rece == 0:
                                                $ ram_rece = 1
                                                $ ram_karty += 1
                                                jump los_ram9_speedfight21
                                            else:
                                                if kostka == 5 and ram_stopy == 0:
                                                    $ ram_stopy = 1
                                                    $ ram_karty += 1
                                                    jump los_ram9_speedfight21
                                                else:
                                                    if kostka == 6 and ram_kolano == 0:
                                                        $ ram_kolano = 1
                                                        $ ram_karty += 1
                                                        jump los_ram9_speedfight21
                                                    else:
                                                        if kostka == 7 and ram_brzuch == 0:
                                                            $ ram_brzuch = 1
                                                            $ ram_karty += 1
                                                            jump los_ram9_speedfight21
                                                        else:
                                                            if kostka == 8 and ram_potylice == 0:
                                                                $ ram_potylice = 1
                                                                $ ram_karty += 1
                                                                jump los_ram9_speedfight21
                                                            else:
                                                                jump los_ram9_speedfight21

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_stopy
                            $ ram_mana -= 1
                            "{i}*Ram próbowała wykonać atak wymierzony w stopy*{/i}"
                            hide p_stopy
                            jump start_speedfight21

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/stopy.mp3"
                            show p_stopy
                            $ ram_mana -= 1
                            $ luszcz_hp_now -= 1
                            "{i}*Ram wykonuje atak wymierzony w stopy*{/i}"
                            hide p_stopy

                            jump start_speedfight21
                        else:
                            play sound "audio/sfx/stopy.mp3"
                            show p_stopy
                            $ ram_mana -= 1
                            "{i}*Ram wykonuje atak wymierzony w stopy*{/i}"
                            show screen luszcz_karty_screen
                            label stopy2_speedfight21:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight21
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz13_speedfight21:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz13_speedfight21
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz13_speedfight21
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz13_speedfight21
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz13_speedfight21
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz13_speedfight21
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz13_speedfight21
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz13_speedfight21
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz13_speedfight21
                                                                                else:
                                                                                    jump los_luszcz13_speedfight21

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_stopy
                                            jump start_speedfight21
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight21
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz14_speedfight21:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz14_speedfight21
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz14_speedfight21
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz14_speedfight21
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz14_speedfight21
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz14_speedfight21
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz14_speedfight21
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz14_speedfight21
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz14_speedfight21
                                                                                else:
                                                                                    jump los_luszcz14_speedfight21

                                            $ ram_shp_now -= 4

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_stopy
                                            jump start_speedfight21

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight21
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz15_speedfight21:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz15_speedfight21
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz15_speedfight21
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz15_speedfight21
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz15_speedfight21
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz15_speedfight21
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz15_speedfight21
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz15_speedfight21
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz15_speedfight21
                                                                                else:
                                                                                    jump los_luszcz15_speedfight21

                                            $ luszcz_hp_now -= 1
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_stopy
                                            jump start_speedfight21
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight21
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz16_speedfight21:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz16_speedfight21
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz16_speedfight21
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz16_speedfight21
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz16_speedfight21
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz16_speedfight21
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz16_speedfight21
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz16_speedfight21
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz16_speedfight21
                                                                                else:
                                                                                    jump los_luszcz16_speedfight21

                                            $ luszcz_hp_now -= 11
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_stopy
                                            jump start_speedfight21

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/stopy.mp3"
                                        $ luszcz_hp_now -= 1
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_stopy

                                        jump start_speedfight21

            if ram_skala == 1 and ram_mana >= 4:
                if ram_mana == 10:
                    $ ram_karty -= 1
                    label los_ram2_speedfight21:
                        if ram_karty == 4:
                            $ ram_skala = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and ram_skala == 0:
                                $ ram_skala = 1
                                $ ram_karty += 1
                                jump los_ram2_speedfight21
                            else:
                                if kostka == 2 and ram_steeeeal == 0:
                                    $ ram_steeeeal = 1
                                    $ ram_karty += 1
                                    jump los_ram2_speedfight21
                                else:
                                    if kostka == 3 and ram_drill == 0:
                                        $ ram_drill = 1
                                        $ ram_karty += 1
                                        jump los_ram2_speedfight21
                                    else:
                                        if kostka == 4 and ram_rece == 0:
                                            $ ram_rece = 1
                                            $ ram_karty += 1
                                            jump los_ram2_speedfight21
                                        else:
                                            if kostka == 5 and ram_stopy == 0:
                                                $ ram_stopy = 1
                                                $ ram_karty += 1
                                                jump los_ram2_speedfight21
                                            else:
                                                if kostka == 6 and ram_kolano == 0:
                                                    $ ram_kolano = 1
                                                    $ ram_karty += 1
                                                    jump los_ram2_speedfight21
                                                else:
                                                    if kostka == 7 and ram_brzuch == 0:
                                                        $ ram_brzuch = 1
                                                        $ ram_karty += 1
                                                        jump los_ram2_speedfight21
                                                    else:
                                                        if kostka == 8 and ram_potylice == 0:
                                                            $ ram_potylice = 1
                                                            $ ram_karty += 1
                                                            jump los_ram2_speedfight21
                                                        else:
                                                            jump los_ram2_speedfight21
                    $ ram_tarcza = 3
                    $ ram_mana -= 4
                    play sound "audio/sfx/shield.mp3"
                    show p_skala
                    "{i}*Ram użyła umięjetności ”Twardy jak Skała”*{/i}"
                    hide p_skala
                    jump start_speedfight21
                
                else:
                    if ram_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if ram_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ ram_karty -= 1
                        label los_ram3_speedfight21:
                            if ram_karty == 4:
                                $ ram_skala = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and ram_skala == 0:
                                    $ ram_skala = 1
                                    $ ram_karty += 1
                                    jump los_ram3_speedfight21
                                else:
                                    if kostka == 2 and ram_steeeeal == 0:
                                        $ ram_steeeeal = 1
                                        $ ram_karty += 1
                                        jump los_ram3_speedfight21
                                    else:
                                        if kostka == 3 and ram_drill == 0:
                                            $ ram_drill = 1
                                            $ ram_karty += 1
                                            jump los_ram3_speedfight21
                                        else:
                                            if kostka == 4 and ram_rece == 0:
                                                $ ram_rece = 1
                                                $ ram_karty += 1
                                                jump los_ram3_speedfight21
                                            else:
                                                if kostka == 5 and ram_stopy == 0:
                                                    $ ram_stopy = 1
                                                    $ ram_karty += 1
                                                    jump los_ram3_speedfight21
                                                else:
                                                    if kostka == 6 and ram_kolano == 0:
                                                        $ ram_kolano = 1
                                                        $ ram_karty += 1
                                                        jump los_ram3_speedfight21
                                                    else:
                                                        if kostka == 7 and ram_brzuch == 0:
                                                            $ ram_brzuch = 1
                                                            $ ram_karty += 1
                                                            jump los_ram3_speedfight21
                                                        else:
                                                            if kostka == 8 and ram_potylice == 0:
                                                                $ ram_potylice = 1
                                                                $ ram_karty += 1
                                                                jump los_ram3_speedfight21
                                                            else:
                                                                jump los_ram3_speedfight21
                        $ ram_tarcza = 3
                        $ ram_mana -= 4
                        play sound "audio/sfx/shield.mp3"
                        show p_skala
                        "{i}*Ram użyła umięjetności ”Twardy jak Skała”*{/i}"
                        hide p_skala
                        jump start_speedfight21

            jump start_speedfight21