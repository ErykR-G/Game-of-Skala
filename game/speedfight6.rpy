label speedfight61_stats:
    default ola_shp = 50
    default ola_shp_now = ola_shp
    default ola_karty = 0
    default ola_mana = 0
    default ola_zrodelko = 1
    default ola_tarcza = 0

    default ola_skala = 0
    default ola_steeeeal = 0
    default ola_drill = 0
    default ola_rece = 0
    default ola_stopy = 0
    default ola_kolano = 0
    default ola_brzuch = 0
    default ola_potylice = 0
    

label speedfight61:
    label wybor_speedfight61:
        stop music
        scene bg bal17
        show ola fight zorder 10 at wrog3
        show screen ola_speedstats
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

        $ ola_shp_now = ola_shp
        $ ola_mana = 0
        $ ola_zrodelko = 1
        $ ola_karty = 0
        $ ola_tarcza = 0

        $ ola_skala = 0
        $ ola_steeeeal = 0
        $ ola_drill = 0
        $ ola_rece = 0
        $ ola_stopy = 0
        $ ola_kolano = 0
        $ ola_brzuch = 0
        $ ola_potylice = 0

        if przebranie == 1:
            show luszcz fight1 zorder 10 at sojusznik3
        else:
            if przebranie == 2:
                show luszcz fight2 zorder 10 at sojusznik3
            else:
                show luszcz fight3 zorder 10 at sojusznik3

        burmistrz "Zaczynajmny!"

        label los_luszcz_speedfight61:
            if luszcz_karty == 4:
                jump los_ola_speedfight61
            else:
                $ kostka = renpy.random.randint(1, 8)
                if kostka == 1 and luszcz_skala == 0:
                    $ luszcz_skala = 1
                    $ luszcz_karty += 1
                    jump los_luszcz_speedfight61
                else:
                    if kostka == 2 and luszcz_steeeeal == 0:
                        $ luszcz_steeeeal = 1
                        $ luszcz_karty += 1
                        jump los_luszcz_speedfight61
                    else:
                        if kostka == 3 and luszcz_drill == 0:
                            $ luszcz_drill = 1
                            $ luszcz_karty += 1
                            jump los_luszcz_speedfight61
                        else:
                            if kostka == 4 and luszcz_rece == 0:
                                $ luszcz_rece = 1
                                $ luszcz_karty += 1
                                jump los_luszcz_speedfight61
                            else:
                                if kostka == 5 and luszcz_stopy == 0:
                                    $ luszcz_stopy = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz_speedfight61
                                else:
                                    if kostka == 6 and luszcz_kolano == 0:
                                        $ luszcz_kolano = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz_speedfight61
                                    else:
                                        if kostka == 7 and luszcz_brzuch == 0:
                                            $ luszcz_brzuch = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz_speedfight61
                                        else:
                                            if kostka == 8 and luszcz_potylice == 0:
                                                $ luszcz_potylice = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz_speedfight61
                                            else:
                                                jump los_luszcz_speedfight61

        label los_ola_speedfight61:
            if ola_karty == 4:
                jump start_speedfight61
            else:
                $ kostka = renpy.random.randint(1, 8)
                if kostka == 1 and ola_skala == 0:
                    $ ola_skala = 1
                    $ ola_karty += 1
                    jump los_ola_speedfight61
                else:
                    if kostka == 2 and ola_steeeeal == 0:
                        $ ola_steeeeal = 1
                        $ ola_karty += 1
                        jump los_ola_speedfight61
                    else:
                        if kostka == 3 and ola_drill == 0:
                            $ ola_drill = 1
                            $ ola_karty += 1
                            jump los_ola_speedfight61
                        else:
                            if kostka == 4 and ola_rece == 0:
                                $ ola_rece = 1
                                $ ola_karty += 1
                                jump los_ola_speedfight61
                            else:
                                if kostka == 5 and ola_stopy == 0:
                                    $ ola_stopy = 1
                                    $ ola_karty += 1
                                    jump los_ola_speedfight61
                                else:
                                    if kostka == 6 and ola_kolano == 0:
                                        $ ola_kolano = 1
                                        $ ola_karty += 1
                                        jump los_ola_speedfight61
                                    else:
                                        if kostka == 7 and ola_brzuch == 0:
                                            $ ola_brzuch = 1
                                            $ ola_karty += 1
                                            jump los_ola_speedfight61
                                        else:
                                            if kostka == 8 and ola_potylice == 0:
                                                $ ola_potylice = 1
                                                $ ola_karty += 1
                                                jump los_ola_speedfight61
                                            else:
                                                jump los_ola_speedfight61


        
    label start_speedfight61:
        show screen luszcz_karty_screen

        if luszcz_hp_now <= 0:
            hide screen ola_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump przegranko_speedfight61
        
        if ola_shp_now <= 0:
            hide screen ola_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump wygranko_speedfight61
        
        if luszcz_mana + luszcz_zrodelko > 10:
            $ luszcz_mana = 10
        else:
            $ luszcz_mana += luszcz_zrodelko

        if ola_mana + ola_zrodelko > 10:
            $ ola_mana = 10
        else:
            $ ola_mana += ola_zrodelko

        if luszcz_tarcza > 0:
            $ luszcz_tarcza -= 1

        label ruch1_speedfight61:
            menu:
                "{b}Twardy jak Skała (4){/b}" if luszcz_skala == 1:
                    if luszcz_mana < 4:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight61
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz1_speedfight61:
                            if luszcz_karty == 4:
                                $ luszcz_skala = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz1_speedfight61
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz1_speedfight61
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz1_speedfight61
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz1_speedfight61
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz1_speedfight61
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz1_speedfight61
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz1_speedfight61
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz1_speedfight61
                                                            else:
                                                                jump los_luszcz1_speedfight61
                        
                        $ luszcz_tarcza = 3
                        $ luszcz_mana -= 4
                        play sound "audio/sfx/shield.mp3"
                        show l_skala
                        hide screen luszcz_karty_screen
                        "{i}Łuszcz użył umięjetności ”Twardy jak Skała”{/i}"
                        hide l_skala
                        jump end_speedfight61

                "{b}Ręce, które leczą (8){/b}" if luszcz_rece == 1:
                    if luszcz_mana < 8:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight61
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz2_speedfight61:
                            if luszcz_karty == 4:
                                $ luszcz_rece = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz2_speedfight61
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz2_speedfight61
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz2_speedfight61
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz2_speedfight61
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz2_speedfight61
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz2_speedfight61
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz2_speedfight61
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz2_speedfight61
                                                            else:
                                                                jump los_luszcz2_speedfight61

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
                        jump end_speedfight61

                "{b}Steeeeal (3){/b}" if luszcz_steeeeal == 1:
                    if luszcz_mana < 3:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight61
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz3_speedfight61:
                            if luszcz_karty == 4:
                                $ luszcz_steeeeal = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz3_speedfight61
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz3_speedfight61
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz3_speedfight61
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz3_speedfight61
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz3_speedfight61
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz3_speedfight61
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz3_speedfight61
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz3_speedfight61
                                                            else:
                                                                jump los_luszcz3_speedfight61

                        if luszcz_mana + ola_mana // 2 <= 10:
                            $ luszcz_mana = luszcz_mana + ola_mana // 2
                        else:
                            $ luszcz_mana = 10
                        
                        $ ola_mana = ola_mana // 2
                        $ luszcz_mana -= 3
                        play sound "audio/sfx/steal.mp3"
                        show l_steeeeal
                        hide screen luszcz_karty_screen
                        "{i}Łuszcz użył umięjetności ”Steeeeal”{/i}"
                        hide l_steeeeal
                        jump end_speedfight61

                "{b}Drill, baby, drill (10){/b}" if luszcz_drill == 1:
                    if luszcz_mana < 10:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight61
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz4_speedfight61:
                            if luszcz_karty == 4:
                                $ luszcz_drill = 2
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz4_speedfight61
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz4_speedfight61
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz4_speedfight61
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz4_speedfight61
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz4_speedfight61
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz4_speedfight61
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz4_speedfight61
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz4_speedfight61
                                                            else:
                                                                jump los_luszcz4_speedfight61

                        $ luszcz_zrodelko += 1
                        $ luszcz_mana -= 10
                        play sound "audio/sfx/drill.mp3"
                        show l_drill
                        hide screen luszcz_karty_screen
                        "{i}Łuszcz użył umięjetności ”Drill, baby, drill”{/i}"
                        hide l_drill
                        jump end_speedfight61

                "{b}Atak wymierzony w stopy (1){/b}" if luszcz_stopy == 1:
                    if luszcz_mana < 1:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight61
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz5_speedfight61:
                            if luszcz_karty == 4:
                                $ luszcz_stopy = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz5_speedfight61
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz5_speedfight61
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz5_speedfight61
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz5_speedfight61
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz5_speedfight61
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz5_speedfight61
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz5_speedfight61
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz5_speedfight61
                                                            else:
                                                                jump los_luszcz5_speedfight61

                        if ola_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_stopy
                            $ luszcz_mana -= 1
                            "{i}*Łuszcz próbował wykonać atak wymierzony w stopy*{/i}"
                            hide l_stopy
                            jump end_speedfight61

                        if ola_kolano == 1 and ola_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ luszcz_hp_now -= 4

                                $ ola_karty -= 1
                                label los_ola10_speedfight61:
                                    if ola_karty == 4:
                                        $ ola_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ola_skala == 0:
                                            $ ola_skala = 1
                                            $ ola_karty += 1
                                            jump los_ola10_speedfight61
                                        else:
                                            if kostka == 2 and ola_steeeeal == 0:
                                                $ ola_steeeeal = 1
                                                $ ola_karty += 1
                                                jump los_ola10_speedfight61
                                            else:
                                                if kostka == 3 and ola_drill == 0:
                                                    $ ola_drill = 1
                                                    $ ola_karty += 1
                                                    jump los_ola10_speedfight61
                                                else:
                                                    if kostka == 4 and ola_rece == 0:
                                                        $ ola_rece = 1
                                                        $ ola_karty += 1
                                                        jump los_ola10_speedfight61
                                                    else:
                                                        if kostka == 5 and ola_stopy == 0:
                                                            $ ola_stopy = 1
                                                            $ ola_karty += 1
                                                            jump los_ola10_speedfight61
                                                        else:
                                                            if kostka == 6 and ola_kolano == 0:
                                                                $ ola_kolano = 1
                                                                $ ola_karty += 1
                                                                jump los_ola10_speedfight61
                                                            else:
                                                                if kostka == 7 and ola_brzuch == 0:
                                                                    $ ola_brzuch = 1
                                                                    $ ola_karty += 1
                                                                    jump los_ola10_speedfight61
                                                                else:
                                                                    if kostka == 8 and ola_potylice == 0:
                                                                        $ ola_potylice = 1
                                                                        $ ola_karty += 1
                                                                        jump los_ola10_speedfight61
                                                                    else:
                                                                        jump los_ola10_speedfight61

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ ola_mana -= 3
                                "{i}*Ola kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_stopy
                                hide p_kolano
                                jump end_speedfight61

                        if ola_stopy == 1 and ola_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ ola_karty -= 1
                                label los_ola11_speedfight61:
                                    if ola_karty == 4:
                                        $ ola_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ola_skala == 0:
                                            $ ola_skala = 1
                                            $ ola_karty += 1
                                            jump los_ola11_speedfight61
                                        else:
                                            if kostka == 2 and ola_steeeeal == 0:
                                                $ ola_steeeeal = 1
                                                $ ola_karty += 1
                                                jump los_ola11_speedfight61
                                            else:
                                                if kostka == 3 and ola_drill == 0:
                                                    $ ola_drill = 1
                                                    $ ola_karty += 1
                                                    jump los_ola11_speedfight61
                                                else:
                                                    if kostka == 4 and ola_rece == 0:
                                                        $ ola_rece = 1
                                                        $ ola_karty += 1
                                                        jump los_ola11_speedfight61
                                                    else:
                                                        if kostka == 5 and ola_stopy == 0:
                                                            $ ola_stopy = 1
                                                            $ ola_karty += 1
                                                            jump los_ola11_speedfight61
                                                        else:
                                                            if kostka == 6 and ola_kolano == 0:
                                                                $ ola_kolano = 1
                                                                $ ola_karty += 1
                                                                jump los_ola11_speedfight61
                                                            else:
                                                                if kostka == 7 and ola_brzuch == 0:
                                                                    $ ola_brzuch = 1
                                                                    $ ola_karty += 1
                                                                    jump los_ola11_speedfight61
                                                                else:
                                                                    if kostka == 8 and ola_potylice == 0:
                                                                        $ ola_potylice = 1
                                                                        $ ola_karty += 1
                                                                        jump los_ola11_speedfight61
                                                                    else:
                                                                        jump los_ola11_speedfight61

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ ola_mana -= 1
                                "{i}*Ola kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_stopy
                                hide p_stopy
                                jump end_speedfight61
                        
                        if ola_brzuch == 1 and ola_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ ola_shp_now -= 1
                                $ ola_karty -= 1
                                label los_ola12_speedfight61:
                                    if ola_karty == 4:
                                        $ ola_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ola_skala == 0:
                                            $ ola_skala = 1
                                            $ ola_karty += 1
                                            jump los_ola12_speedfight61
                                        else:
                                            if kostka == 2 and ola_steeeeal == 0:
                                                $ ola_steeeeal = 1
                                                $ ola_karty += 1
                                                jump los_ola12_speedfight61
                                            else:
                                                if kostka == 3 and ola_drill == 0:
                                                    $ ola_drill = 1
                                                    $ ola_karty += 1
                                                    jump los_ola12_speedfight61
                                                else:
                                                    if kostka == 4 and ola_rece == 0:
                                                        $ ola_rece = 1
                                                        $ ola_karty += 1
                                                        jump los_ola12_speedfight61
                                                    else:
                                                        if kostka == 5 and ola_stopy == 0:
                                                            $ ola_stopy = 1
                                                            $ ola_karty += 1
                                                            jump los_ola12_speedfight61
                                                        else:
                                                            if kostka == 6 and ola_kolano == 0:
                                                                $ ola_kolano = 1
                                                                $ ola_karty += 1
                                                                jump los_ola12_speedfight61
                                                            else:
                                                                if kostka == 7 and ola_brzuch == 0:
                                                                    $ ola_brzuch = 1
                                                                    $ ola_karty += 1
                                                                    jump los_ola12_speedfight61
                                                                else:
                                                                    if kostka == 8 and ola_potylice == 0:
                                                                        $ ola_potylice = 1
                                                                        $ ola_karty += 1
                                                                        jump los_ola12_speedfight61
                                                                    else:
                                                                        jump los_ola12_speedfight61

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ ola_mana -= 5
                                "{i}*Ola kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_stopy
                                hide p_brzuch
                                jump end_speedfight61
                        
                        if ola_potylice == 1 and ola_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/stopy.mp3"
                                hide screen luszcz_karty_screen
                                show l_stopy
                                $ luszcz_mana -= 1
                                "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"

                                $ ola_shp_now -= 11
                                $ ola_karty -= 1
                                label los_ola13_speedfight61:
                                    if ola_karty == 4:
                                        $ ola_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ola_skala == 0:
                                            $ ola_skala = 1
                                            $ ola_karty += 1
                                            jump los_ola13_speedfight61
                                        else:
                                            if kostka == 2 and ola_steeeeal == 0:
                                                $ ola_steeeeal = 1
                                                $ ola_karty += 1
                                                jump los_ola13_speedfight61
                                            else:
                                                if kostka == 3 and ola_drill == 0:
                                                    $ ola_drill = 1
                                                    $ ola_karty += 1
                                                    jump los_ola13_speedfight61
                                                else:
                                                    if kostka == 4 and ola_rece == 0:
                                                        $ ola_rece = 1
                                                        $ ola_karty += 1
                                                        jump los_ola13_speedfight61
                                                    else:
                                                        if kostka == 5 and ola_stopy == 0:
                                                            $ ola_stopy = 1
                                                            $ ola_karty += 1
                                                            jump los_ola13_speedfight61
                                                        else:
                                                            if kostka == 6 and ola_kolano == 0:
                                                                $ ola_kolano = 1
                                                                $ ola_karty += 1
                                                                jump los_ola13_speedfight61
                                                            else:
                                                                if kostka == 7 and ola_brzuch == 0:
                                                                    $ ola_brzuch = 1
                                                                    $ ola_karty += 1
                                                                    jump los_ola13_speedfight61
                                                                else:
                                                                    if kostka == 8 and ola_potylice == 0:
                                                                        $ ola_potylice = 1
                                                                        $ ola_karty += 1
                                                                        jump los_ola13_speedfight61
                                                                    else:
                                                                        jump los_ola13_speedfight61

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ ola_mana -= 7
                                "{i}*Ola kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_stopy
                                hide p_potylice
                                jump end_speedfight61
                        
                        play sound "audio/sfx/stopy.mp3"
                        hide screen luszcz_karty_screen
                        show l_stopy
                        $ luszcz_mana -= 1
                        $ ola_shp_now -= 1
                        "{i}*Łuszcz wykonuje atak wymierzony w stopy*{/i}"
                        hide l_stopy
                        jump end_speedfight61

                "{b}Atak wymierzony w kolano (3){/b}" if luszcz_kolano == 1:
                    if luszcz_mana < 3:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight61
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz6_speedfight61:
                            if luszcz_karty == 4:
                                $ luszcz_kolano = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz6_speedfight61
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz6_speedfight61
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz6_speedfight61
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz6_speedfight61
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz6_speedfight61
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz6_speedfight61
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz6_speedfight61
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz6_speedfight61
                                                            else:
                                                                jump los_luszcz6_speedfight61

                        if ola_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_kolano
                            $ luszcz_mana -= 3
                            "{i}*Łuszcz próbował wykonać atak wymierzony w kolano*{/i}"
                            hide l_kolano
                            jump end_speedfight61

                        if ola_brzuch == 1 and ola_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ luszcz_hp_now -= 7
                                $ ola_karty -= 1
                                label los_ola14_speedfight61:
                                    if ola_karty == 4:
                                        $ ola_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ola_skala == 0:
                                            $ ola_skala = 1
                                            $ ola_karty += 1
                                            jump los_ola14_speedfight61
                                        else:
                                            if kostka == 2 and ola_steeeeal == 0:
                                                $ ola_steeeeal = 1
                                                $ ola_karty += 1
                                                jump los_ola14_speedfight61
                                            else:
                                                if kostka == 3 and ola_drill == 0:
                                                    $ ola_drill = 1
                                                    $ ola_karty += 1
                                                    jump los_ola14_speedfight61
                                                else:
                                                    if kostka == 4 and ola_rece == 0:
                                                        $ ola_rece = 1
                                                        $ ola_karty += 1
                                                        jump los_ola14_speedfight61
                                                    else:
                                                        if kostka == 5 and ola_stopy == 0:
                                                            $ ola_stopy = 1
                                                            $ ola_karty += 1
                                                            jump los_ola14_speedfight61
                                                        else:
                                                            if kostka == 6 and ola_kolano == 0:
                                                                $ ola_kolano = 1
                                                                $ ola_karty += 1
                                                                jump los_ola14_speedfight61
                                                            else:
                                                                if kostka == 7 and ola_brzuch == 0:
                                                                    $ ola_brzuch = 1
                                                                    $ ola_karty += 1
                                                                    jump los_ola14_speedfight61
                                                                else:
                                                                    if kostka == 8 and ola_potylice == 0:
                                                                        $ ola_potylice = 1
                                                                        $ ola_karty += 1
                                                                        jump los_ola14_speedfight61
                                                                    else:
                                                                        jump los_ola14_speedfight61

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ ola_mana -= 5
                                "{i}*Ola kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_kolano
                                hide p_brzuch
                                jump end_speedfight61
                        
                        if ola_kolano == 1 and ola_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ ola_karty -= 1
                                label los_ola15_speedfight61:
                                    if ola_karty == 4:
                                        $ ola_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ola_skala == 0:
                                            $ ola_skala = 1
                                            $ ola_karty += 1
                                            jump los_ola15_speedfight61
                                        else:
                                            if kostka == 2 and ola_steeeeal == 0:
                                                $ ola_steeeeal = 1
                                                $ ola_karty += 1
                                                jump los_ola15_speedfight61
                                            else:
                                                if kostka == 3 and ola_drill == 0:
                                                    $ ola_drill = 1
                                                    $ ola_karty += 1
                                                    jump los_ola15_speedfight61
                                                else:
                                                    if kostka == 4 and ola_rece == 0:
                                                        $ ola_rece = 1
                                                        $ ola_karty += 1
                                                        jump los_ola15_speedfight61
                                                    else:
                                                        if kostka == 5 and ola_stopy == 0:
                                                            $ ola_stopy = 1
                                                            $ ola_karty += 1
                                                            jump los_ola15_speedfight61
                                                        else:
                                                            if kostka == 6 and ola_kolano == 0:
                                                                $ ola_kolano = 1
                                                                $ ola_karty += 1
                                                                jump los_ola15_speedfight61
                                                            else:
                                                                if kostka == 7 and ola_brzuch == 0:
                                                                    $ ola_brzuch = 1
                                                                    $ ola_karty += 1
                                                                    jump los_ola15_speedfight61
                                                                else:
                                                                    if kostka == 8 and ola_potylice == 0:
                                                                        $ ola_potylice = 1
                                                                        $ ola_karty += 1
                                                                        jump los_ola15_speedfight61
                                                                    else:
                                                                        jump los_ola15_speedfight61

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ ola_mana -= 3
                                "{i}*Ola kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_kolano
                                hide p_kolano
                                jump end_speedfight61
                        
                        if ola_potylice == 1 and ola_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ ola_shp_now -= 4
                                $ ola_karty -= 1
                                label los_ola16_speedfight61:
                                    if ola_karty == 4:
                                        $ ola_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ola_skala == 0:
                                            $ ola_skala = 1
                                            $ ola_karty += 1
                                            jump los_ola16_speedfight61
                                        else:
                                            if kostka == 2 and ola_steeeeal == 0:
                                                $ ola_steeeeal = 1
                                                $ ola_karty += 1
                                                jump los_ola16_speedfight61
                                            else:
                                                if kostka == 3 and ola_drill == 0:
                                                    $ ola_drill = 1
                                                    $ ola_karty += 1
                                                    jump los_ola16_speedfight61
                                                else:
                                                    if kostka == 4 and ola_rece == 0:
                                                        $ ola_rece = 1
                                                        $ ola_karty += 1
                                                        jump los_ola16_speedfight61
                                                    else:
                                                        if kostka == 5 and ola_stopy == 0:
                                                            $ ola_stopy = 1
                                                            $ ola_karty += 1
                                                            jump los_ola16_speedfight61
                                                        else:
                                                            if kostka == 6 and ola_kolano == 0:
                                                                $ ola_kolano = 1
                                                                $ ola_karty += 1
                                                                jump los_ola16_speedfight61
                                                            else:
                                                                if kostka == 7 and ola_brzuch == 0:
                                                                    $ ola_brzuch = 1
                                                                    $ ola_karty += 1
                                                                    jump los_ola16_speedfight61
                                                                else:
                                                                    if kostka == 8 and ola_potylice == 0:
                                                                        $ ola_potylice = 1
                                                                        $ ola_karty += 1
                                                                        jump los_ola16_speedfight61
                                                                    else:
                                                                        jump los_ola16_speedfight61

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ ola_mana -= 7
                                "{i}*Ola kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_kolano
                                hide p_potylice
                                jump end_speedfight61
                        
                        if ola_stopy == 1 and ola_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/kolano.mp3"
                                hide screen luszcz_karty_screen
                                show l_kolano
                                $ luszcz_mana -= 3
                                "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"

                                $ ola_shp_now -= 5
                                $ ola_karty -= 1
                                label los_ola17_speedfight61:
                                    if ola_karty == 4:
                                        $ ola_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ola_skala == 0:
                                            $ ola_skala = 1
                                            $ ola_karty += 1
                                            jump los_ola17_speedfight61
                                        else:
                                            if kostka == 2 and ola_steeeeal == 0:
                                                $ ola_steeeeal = 1
                                                $ ola_karty += 1
                                                jump los_ola17_speedfight61
                                            else:
                                                if kostka == 3 and ola_drill == 0:
                                                    $ ola_drill = 1
                                                    $ ola_karty += 1
                                                    jump los_ola17_speedfight61
                                                else:
                                                    if kostka == 4 and ola_rece == 0:
                                                        $ ola_rece = 1
                                                        $ ola_karty += 1
                                                        jump los_ola17_speedfight61
                                                    else:
                                                        if kostka == 5 and ola_stopy == 0:
                                                            $ ola_stopy = 1
                                                            $ ola_karty += 1
                                                            jump los_ola17_speedfight61
                                                        else:
                                                            if kostka == 6 and ola_kolano == 0:
                                                                $ ola_kolano = 1
                                                                $ ola_karty += 1
                                                                jump los_ola17_speedfight61
                                                            else:
                                                                if kostka == 7 and ola_brzuch == 0:
                                                                    $ ola_brzuch = 1
                                                                    $ ola_karty += 1
                                                                    jump los_ola17_speedfight61
                                                                else:
                                                                    if kostka == 8 and ola_potylice == 0:
                                                                        $ ola_potylice = 1
                                                                        $ ola_karty += 1
                                                                        jump los_ola17_speedfight61
                                                                    else:
                                                                        jump los_ola17_speedfight61

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ ola_mana -= 1
                                "{i}*Ola kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_kolano
                                hide p_stopy
                                jump end_speedfight61
                        
                        play sound "audio/sfx/kolano.mp3"
                        hide screen luszcz_karty_screen
                        show l_kolano
                        $ luszcz_mana -= 3
                        $ ola_shp_now -= 4
                        "{i}*Łuszcz wykonuje atak wymierzony w kolano*{/i}"
                        hide l_kolano
                        jump end_speedfight61

                "{b}Atak wymierzony w brzuch (5){/b}" if luszcz_brzuch == 1:
                    if luszcz_mana < 5:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight61
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz7_speedfight61:
                            if luszcz_karty == 4:
                                $ luszcz_brzuch = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz7_speedfight61
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz7_speedfight61
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz7_speedfight61
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz7_speedfight61
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz7_speedfight61
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz7_speedfight61
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz7_speedfight61
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz7_speedfight61
                                                            else:
                                                                jump los_luszcz7_speedfight61

                        if ola_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_brzuch
                            $ luszcz_mana -= 5
                            "{i}*Łuszcz próbował wykonać atak wymierzony w brzuch*{/i}"
                            hide l_brzuch
                            jump end_speedfight61

                        if ola_potylice == 1 and ola_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ luszcz_hp_now -= 10
                                $ ola_karty -= 1
                                label los_ola18_speedfight61:
                                    if ola_karty == 4:
                                        $ ola_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ola_skala == 0:
                                            $ ola_skala = 1
                                            $ ola_karty += 1
                                            jump los_ola18_speedfight61
                                        else:
                                            if kostka == 2 and ola_steeeeal == 0:
                                                $ ola_steeeeal = 1
                                                $ ola_karty += 1
                                                jump los_ola18_speedfight61
                                            else:
                                                if kostka == 3 and ola_drill == 0:
                                                    $ ola_drill = 1
                                                    $ ola_karty += 1
                                                    jump los_ola18_speedfight61
                                                else:
                                                    if kostka == 4 and ola_rece == 0:
                                                        $ ola_rece = 1
                                                        $ ola_karty += 1
                                                        jump los_ola18_speedfight61
                                                    else:
                                                        if kostka == 5 and ola_stopy == 0:
                                                            $ ola_stopy = 1
                                                            $ ola_karty += 1
                                                            jump los_ola18_speedfight61
                                                        else:
                                                            if kostka == 6 and ola_kolano == 0:
                                                                $ ola_kolano = 1
                                                                $ ola_karty += 1
                                                                jump los_ola18_speedfight61
                                                            else:
                                                                if kostka == 7 and ola_brzuch == 0:
                                                                    $ ola_brzuch = 1
                                                                    $ ola_karty += 1
                                                                    jump los_ola18_speedfight61
                                                                else:
                                                                    if kostka == 8 and ola_potylice == 0:
                                                                        $ ola_potylice = 1
                                                                        $ ola_karty += 1
                                                                        jump los_ola18_speedfight61
                                                                    else:
                                                                        jump los_ola18_speedfight61

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ ola_mana -= 7
                                "{i}*Ola kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_brzuch
                                hide p_potylice
                                jump end_speedfight61

                        if ola_brzuch == 1 and ola_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ ola_karty -= 1
                                label los_ola19_speedfight61:
                                    if ola_karty == 4:
                                        $ ola_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ola_skala == 0:
                                            $ ola_skala = 1
                                            $ ola_karty += 1
                                            jump los_ola19_speedfight61
                                        else:
                                            if kostka == 2 and ola_steeeeal == 0:
                                                $ ola_steeeeal = 1
                                                $ ola_karty += 1
                                                jump los_ola19_speedfight61
                                            else:
                                                if kostka == 3 and ola_drill == 0:
                                                    $ ola_drill = 1
                                                    $ ola_karty += 1
                                                    jump los_ola19_speedfight61
                                                else:
                                                    if kostka == 4 and ola_rece == 0:
                                                        $ ola_rece = 1
                                                        $ ola_karty += 1
                                                        jump los_ola19_speedfight61
                                                    else:
                                                        if kostka == 5 and ola_stopy == 0:
                                                            $ ola_stopy = 1
                                                            $ ola_karty += 1
                                                            jump los_ola19_speedfight61
                                                        else:
                                                            if kostka == 6 and ola_kolano == 0:
                                                                $ ola_kolano = 1
                                                                $ ola_karty += 1
                                                                jump los_ola19_speedfight61
                                                            else:
                                                                if kostka == 7 and ola_brzuch == 0:
                                                                    $ ola_brzuch = 1
                                                                    $ ola_karty += 1
                                                                    jump los_ola19_speedfight61
                                                                else:
                                                                    if kostka == 8 and ola_potylice == 0:
                                                                        $ ola_potylice = 1
                                                                        $ ola_karty += 1
                                                                        jump los_ola19_speedfight61
                                                                    else:
                                                                        jump los_ola19_speedfight61

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ ola_mana -= 5
                                "{i}*Ola kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_brzuch
                                hide p_brzuch
                                jump end_speedfight61
                        
                        if ola_stopy == 1 and ola_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ ola_shp_now -= 7
                                $ ola_karty -= 1
                                label los_ola20_speedfight61:
                                    if ola_karty == 4:
                                        $ ola_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ola_skala == 0:
                                            $ ola_skala = 1
                                            $ ola_karty += 1
                                            jump los_ola20_speedfight61
                                        else:
                                            if kostka == 2 and ola_steeeeal == 0:
                                                $ ola_steeeeal = 1
                                                $ ola_karty += 1
                                                jump los_ola20_speedfight61
                                            else:
                                                if kostka == 3 and ola_drill == 0:
                                                    $ ola_drill = 1
                                                    $ ola_karty += 1
                                                    jump los_ola20_speedfight61
                                                else:
                                                    if kostka == 4 and ola_rece == 0:
                                                        $ ola_rece = 1
                                                        $ ola_karty += 1
                                                        jump los_ola20_speedfight61
                                                    else:
                                                        if kostka == 5 and ola_stopy == 0:
                                                            $ ola_stopy = 1
                                                            $ ola_karty += 1
                                                            jump los_ola20_speedfight61
                                                        else:
                                                            if kostka == 6 and ola_kolano == 0:
                                                                $ ola_kolano = 1
                                                                $ ola_karty += 1
                                                                jump los_ola20_speedfight61
                                                            else:
                                                                if kostka == 7 and ola_brzuch == 0:
                                                                    $ ola_brzuch = 1
                                                                    $ ola_karty += 1
                                                                    jump los_ola20_speedfight61
                                                                else:
                                                                    if kostka == 8 and ola_potylice == 0:
                                                                        $ ola_potylice = 1
                                                                        $ ola_karty += 1
                                                                        jump los_ola20_speedfight61
                                                                    else:
                                                                        jump los_ola20_speedfight61

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ ola_mana -= 1
                                "{i}*Ola kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_brzuch
                                hide p_stopy
                                jump end_speedfight61
                        
                        if ola_kolano == 1 and ola_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/brzuch.mp3"
                                hide screen luszcz_karty_screen
                                show l_brzuch
                                $ luszcz_mana -= 5
                                "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"

                                $ ola_shp_now -= 11
                                $ ola_karty -= 1
                                label los_ola21_speedfight61:
                                    if ola_karty == 4:
                                        $ ola_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ola_skala == 0:
                                            $ ola_skala = 1
                                            $ ola_karty += 1
                                            jump los_ola21_speedfight61
                                        else:
                                            if kostka == 2 and ola_steeeeal == 0:
                                                $ ola_steeeeal = 1
                                                $ ola_karty += 1
                                                jump los_ola21_speedfight61
                                            else:
                                                if kostka == 3 and ola_drill == 0:
                                                    $ ola_drill = 1
                                                    $ ola_karty += 1
                                                    jump los_ola21_speedfight61
                                                else:
                                                    if kostka == 4 and ola_rece == 0:
                                                        $ ola_rece = 1
                                                        $ ola_karty += 1
                                                        jump los_ola21_speedfight61
                                                    else:
                                                        if kostka == 5 and ola_stopy == 0:
                                                            $ ola_stopy = 1
                                                            $ ola_karty += 1
                                                            jump los_ola21_speedfight61
                                                        else:
                                                            if kostka == 6 and ola_kolano == 0:
                                                                $ ola_kolano = 1
                                                                $ ola_karty += 1
                                                                jump los_ola21_speedfight61
                                                            else:
                                                                if kostka == 7 and ola_brzuch == 0:
                                                                    $ ola_brzuch = 1
                                                                    $ ola_karty += 1
                                                                    jump los_ola21_speedfight61
                                                                else:
                                                                    if kostka == 8 and ola_potylice == 0:
                                                                        $ ola_potylice = 1
                                                                        $ ola_karty += 1
                                                                        jump los_ola21_speedfight61
                                                                    else:
                                                                        jump los_ola21_speedfight61

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ ola_mana -= 3
                                "{i}*Ola kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_brzuch
                                hide p_kolano
                                jump end_speedfight61
                        
                        play sound "audio/sfx/brzuch.mp3"
                        hide screen luszcz_karty_screen
                        show l_brzuch
                        $ luszcz_mana -= 5
                        $ ola_shp_now -= 7
                        "{i}*Łuszcz wykonuje atak wymierzony w brzuch*{/i}"
                        hide l_brzuch
                        jump end_speedfight61

                "{b}Atak wymierzony w potylicę (7){/b}" if luszcz_potylice == 1:
                    if luszcz_mana < 7:
                        hide screen luszcz_karty_screen
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        show screen luszcz_karty_screen
                        jump ruch1_speedfight61
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz8_speedfight61:
                            if luszcz_karty == 4:
                                $ luszcz_potylice = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and luszcz_skala == 0:
                                    $ luszcz_skala = 1
                                    $ luszcz_karty += 1
                                    jump los_luszcz8_speedfight61
                                else:
                                    if kostka == 2 and luszcz_steeeeal == 0:
                                        $ luszcz_steeeeal = 1
                                        $ luszcz_karty += 1
                                        jump los_luszcz8_speedfight61
                                    else:
                                        if kostka == 3 and luszcz_drill == 0:
                                            $ luszcz_drill = 1
                                            $ luszcz_karty += 1
                                            jump los_luszcz8_speedfight61
                                        else:
                                            if kostka == 4 and luszcz_rece == 0:
                                                $ luszcz_rece = 1
                                                $ luszcz_karty += 1
                                                jump los_luszcz8_speedfight61
                                            else:
                                                if kostka == 5 and luszcz_stopy == 0:
                                                    $ luszcz_stopy = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz8_speedfight61
                                                else:
                                                    if kostka == 6 and luszcz_kolano == 0:
                                                        $ luszcz_kolano = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz8_speedfight61
                                                    else:
                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                            $ luszcz_brzuch = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz8_speedfight61
                                                        else:
                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                $ luszcz_potylice = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz8_speedfight61
                                                            else:
                                                                jump los_luszcz8_speedfight61
                        
                        if ola_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            hide screen luszcz_karty_screen
                            show l_potylice
                            $ luszcz_mana -= 7
                            "{i}*Łuszcz próbował wykonać atak wymierzony w potylicę*{/i}"
                            hide l_potylice
                            jump end_speedfight61

                        if ola_stopy == 1 and ola_mana >= 1:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ luszcz_hp_now -= 1
                                $ ola_karty -= 1
                                label los_ola22_speedfight61:
                                    if ola_karty == 4:
                                        $ ola_stopy = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ola_skala == 0:
                                            $ ola_skala = 1
                                            $ ola_karty += 1
                                            jump los_ola22_speedfight61
                                        else:
                                            if kostka == 2 and ola_steeeeal == 0:
                                                $ ola_steeeeal = 1
                                                $ ola_karty += 1
                                                jump los_ola22_speedfight61
                                            else:
                                                if kostka == 3 and ola_drill == 0:
                                                    $ ola_drill = 1
                                                    $ ola_karty += 1
                                                    jump los_ola22_speedfight61
                                                else:
                                                    if kostka == 4 and ola_rece == 0:
                                                        $ ola_rece = 1
                                                        $ ola_karty += 1
                                                        jump los_ola22_speedfight61
                                                    else:
                                                        if kostka == 5 and ola_stopy == 0:
                                                            $ ola_stopy = 1
                                                            $ ola_karty += 1
                                                            jump los_ola22_speedfight61
                                                        else:
                                                            if kostka == 6 and ola_kolano == 0:
                                                                $ ola_kolano = 1
                                                                $ ola_karty += 1
                                                                jump los_ola22_speedfight61
                                                            else:
                                                                if kostka == 7 and ola_brzuch == 0:
                                                                    $ ola_brzuch = 1
                                                                    $ ola_karty += 1
                                                                    jump los_ola22_speedfight61
                                                                else:
                                                                    if kostka == 8 and ola_potylice == 0:
                                                                        $ ola_potylice = 1
                                                                        $ ola_karty += 1
                                                                        jump los_ola22_speedfight61
                                                                    else:
                                                                        jump los_ola22_speedfight61

                                play sound "audio/sfx/stopy.mp3"
                                show p_stopy
                                $ ola_mana -= 1
                                "{i}*Ola kontruje go atakiem wymierzonym w stopy*{/i}"
                                hide l_potylice
                                hide p_stopy
                                jump end_speedfight61
                        
                        if ola_potylice == 1 and ola_mana >= 7:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ ola_karty -= 1
                                label los_ola23_speedfight61:
                                    if ola_karty == 4:
                                        $ ola_potylice = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ola_skala == 0:
                                            $ ola_skala = 1
                                            $ ola_karty += 1
                                            jump los_ola23_speedfight61
                                        else:
                                            if kostka == 2 and ola_steeeeal == 0:
                                                $ ola_steeeeal = 1
                                                $ ola_karty += 1
                                                jump los_ola23_speedfight61
                                            else:
                                                if kostka == 3 and ola_drill == 0:
                                                    $ ola_drill = 1
                                                    $ ola_karty += 1
                                                    jump los_ola23_speedfight61
                                                else:
                                                    if kostka == 4 and ola_rece == 0:
                                                        $ ola_rece = 1
                                                        $ ola_karty += 1
                                                        jump los_ola23_speedfight61
                                                    else:
                                                        if kostka == 5 and ola_stopy == 0:
                                                            $ ola_stopy = 1
                                                            $ ola_karty += 1
                                                            jump los_ola23_speedfight61
                                                        else:
                                                            if kostka == 6 and ola_kolano == 0:
                                                                $ ola_kolano = 1
                                                                $ ola_karty += 1
                                                                jump los_ola23_speedfight61
                                                            else:
                                                                if kostka == 7 and ola_brzuch == 0:
                                                                    $ ola_brzuch = 1
                                                                    $ ola_karty += 1
                                                                    jump los_ola23_speedfight61
                                                                else:
                                                                    if kostka == 8 and ola_potylice == 0:
                                                                        $ ola_potylice = 1
                                                                        $ ola_karty += 1
                                                                        jump los_ola23_speedfight61
                                                                    else:
                                                                        jump los_ola23_speedfight61

                                play sound "audio/sfx/potylice.mp3"
                                show p_potylice
                                $ ola_mana -= 1
                                "{i}*Ola kontruje go atakiem wymierzonym w potylicę*{/i}"
                                hide l_potylice
                                hide p_potylice
                                jump end_speedfight61
                        
                        if ola_kolano == 1 and ola_mana >= 3:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ ola_shp_now -= 10
                                $ ola_karty -= 1
                                label los_ola24_speedfight61:
                                    if ola_karty == 4:
                                        $ ola_kolano = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ola_skala == 0:
                                            $ ola_skala = 1
                                            $ ola_karty += 1
                                            jump los_ola24_speedfight61
                                        else:
                                            if kostka == 2 and ola_steeeeal == 0:
                                                $ ola_steeeeal = 1
                                                $ ola_karty += 1
                                                jump los_ola24_speedfight61
                                            else:
                                                if kostka == 3 and ola_drill == 0:
                                                    $ ola_drill = 1
                                                    $ ola_karty += 1
                                                    jump los_ola24_speedfight61
                                                else:
                                                    if kostka == 4 and ola_rece == 0:
                                                        $ ola_rece = 1
                                                        $ ola_karty += 1
                                                        jump los_ola24_speedfight61
                                                    else:
                                                        if kostka == 5 and ola_stopy == 0:
                                                            $ ola_stopy = 1
                                                            $ ola_karty += 1
                                                            jump los_ola24_speedfight61
                                                        else:
                                                            if kostka == 6 and ola_kolano == 0:
                                                                $ ola_kolano = 1
                                                                $ ola_karty += 1
                                                                jump los_ola24_speedfight61
                                                            else:
                                                                if kostka == 7 and ola_brzuch == 0:
                                                                    $ ola_brzuch = 1
                                                                    $ ola_karty += 1
                                                                    jump los_ola24_speedfight61
                                                                else:
                                                                    if kostka == 8 and ola_potylice == 0:
                                                                        $ ola_potylice = 1
                                                                        $ ola_karty += 1
                                                                        jump los_ola24_speedfight61
                                                                    else:
                                                                        jump los_ola24_speedfight61

                                play sound "audio/sfx/kolano.mp3"
                                show p_kolano
                                $ ola_mana -= 3
                                "{i}*Ola kontruje go atakiem wymierzonym w kolano*{/i}"
                                hide l_potylice
                                hide p_kolano
                                jump end_speedfight61
                        
                        if ola_brzuch == 1 and ola_mana >= 5:
                            $ kostka = renpy.random.randint(1, 2)
                            if kostka == 1:
                                play sound "audio/sfx/potylice.mp3"
                                hide screen luszcz_karty_screen
                                show l_potylice
                                $ luszcz_mana -= 7
                                "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"

                                $ ola_shp_now -= 17
                                $ ola_karty -= 1
                                label los_ola25_speedfight61:
                                    if ola_karty == 4:
                                        $ ola_brzuch = 0
                                    else:
                                        $ kostka = renpy.random.randint(1, 8)
                                        if kostka == 1 and ola_skala == 0:
                                            $ ola_skala = 1
                                            $ ola_karty += 1
                                            jump los_ola25_speedfight61
                                        else:
                                            if kostka == 2 and ola_steeeeal == 0:
                                                $ ola_steeeeal = 1
                                                $ ola_karty += 1
                                                jump los_ola25_speedfight61
                                            else:
                                                if kostka == 3 and ola_drill == 0:
                                                    $ ola_drill = 1
                                                    $ ola_karty += 1
                                                    jump los_ola25_speedfight61
                                                else:
                                                    if kostka == 4 and ola_rece == 0:
                                                        $ ola_rece = 1
                                                        $ ola_karty += 1
                                                        jump los_ola25_speedfight61
                                                    else:
                                                        if kostka == 5 and ola_stopy == 0:
                                                            $ ola_stopy = 1
                                                            $ ola_karty += 1
                                                            jump los_ola25_speedfight61
                                                        else:
                                                            if kostka == 6 and ola_kolano == 0:
                                                                $ ola_kolano = 1
                                                                $ ola_karty += 1
                                                                jump los_ola25_speedfight61
                                                            else:
                                                                if kostka == 7 and ola_brzuch == 0:
                                                                    $ ola_brzuch = 1
                                                                    $ ola_karty += 1
                                                                    jump los_ola25_speedfight61
                                                                else:
                                                                    if kostka == 8 and ola_potylice == 0:
                                                                        $ ola_potylice = 1
                                                                        $ ola_karty += 1
                                                                        jump los_ola25_speedfight61
                                                                    else:
                                                                        jump los_ola25_speedfight61

                                play sound "audio/sfx/brzuch.mp3"
                                show p_brzuch
                                $ ola_mana -= 5
                                "{i}*Ola kontruje go atakiem wymierzonym w brzuch*{/i}"
                                hide l_potylice
                                hide p_brzuch
                                jump end_speedfight61
                        
                        play sound "audio/sfx/potylice.mp3"
                        hide screen luszcz_karty_screen
                        show l_potylice
                        $ luszcz_mana -= 7
                        $ ola_shp_now -= 10
                        "{i}*Łuszcz wykonuje atak wymierzony w potylicę*{/i}"
                        hide l_potylice
                        jump end_speedfight61

                "{b}Czekaj{/b}":
                    hide screen luszcz_karty_screen
                    jump end_speedfight61

    label end_speedfight61:
        if luszcz_hp_now <= 0:
            hide screen ola_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump przegranko_speedfight61
        
        if ola_shp_now <= 0:
            hide screen ola_speedstats
            hide screen luszcz3_speedstats
            hide screen luszcz_karty_screen
            jump wygranko_speedfight61
        
        if ola_tarcza > 0:
            $ ola_tarcza -= 1
        
        label ruch2_speedfight61:
            if ola_drill == 1 and ola_mana == 10:
                $ ola_karty -= 1
                label los_ola1_speedfight61:
                    if ola_karty == 4:
                        $ ola_drill = 2
                    else:
                        $ kostka = renpy.random.randint(1, 8)
                        if kostka == 1 and ola_skala == 0:
                            $ ola_skala = 1
                            $ ola_karty += 1
                            jump los_ola1_speedfight61
                        else:
                            if kostka == 2 and ola_steeeeal == 0:
                                $ ola_steeeeal = 1
                                $ ola_karty += 1
                                jump los_ola1_speedfight61
                            else:
                                if kostka == 3 and ola_drill == 0:
                                    $ ola_drill = 1
                                    $ ola_karty += 1
                                    jump los_ola1_speedfight61
                                else:
                                    if kostka == 4 and ola_rece == 0:
                                        $ ola_rece = 1
                                        $ ola_karty += 1
                                        jump los_ola1_speedfight61
                                    else:
                                        if kostka == 5 and ola_stopy == 0:
                                            $ ola_stopy = 1
                                            $ ola_karty += 1
                                            jump los_ola1_speedfight61
                                        else:
                                            if kostka == 6 and ola_kolano == 0:
                                                $ ola_kolano = 1
                                                $ ola_karty += 1
                                                jump los_ola1_speedfight61
                                            else:
                                                if kostka == 7 and ola_brzuch == 0:
                                                    $ ola_brzuch = 1
                                                    $ ola_karty += 1
                                                    jump los_ola1_speedfight61
                                                else:
                                                    if kostka == 8 and ola_potylice == 0:
                                                        $ ola_potylice = 1
                                                        $ ola_karty += 1
                                                        jump los_ola1_speedfight61
                                                    else:
                                                        jump los_ola1_speedfight61
                $ ola_zrodelko += 1
                $ ola_mana -= 10
                play sound "audio/sfx/drill.mp3"
                show p_drill
                "{i}*Ola użyła umięjetności ”Drill, baby, drill”*{/i}"
                hide p_drill
                jump start_speedfight61

            if ola_potylice == 1 and ola_mana >= 7:
                if ola_mana == 10:
                    $ ola_karty -= 1
                    label los_ola67_speedfight61:
                        if ola_karty == 4:
                            $ ola_potylice = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and ola_skala == 0:
                                $ ola_skala = 1
                                $ ola_karty += 1
                                jump los_ola67_speedfight61
                            else:
                                if kostka == 2 and ola_steeeeal == 0:
                                    $ ola_steeeeal = 1
                                    $ ola_karty += 1
                                    jump los_ola67_speedfight61
                                else:
                                    if kostka == 3 and ola_drill == 0:
                                        $ ola_drill = 1
                                        $ ola_karty += 1
                                        jump los_ola67_speedfight61
                                    else:
                                        if kostka == 4 and ola_rece == 0:
                                            $ ola_rece = 1
                                            $ ola_karty += 1
                                            jump los_ola67_speedfight61
                                        else:
                                            if kostka == 5 and ola_stopy == 0:
                                                $ ola_stopy = 1
                                                $ ola_karty += 1
                                                jump los_ola67_speedfight61
                                            else:
                                                if kostka == 6 and ola_kolano == 0:
                                                    $ ola_kolano = 1
                                                    $ ola_karty += 1
                                                    jump los_ola67_speedfight61
                                                else:
                                                    if kostka == 7 and ola_brzuch == 0:
                                                        $ ola_brzuch = 1
                                                        $ ola_karty += 1
                                                        jump los_ola67_speedfight61
                                                    else:
                                                        if kostka == 8 and ola_potylice == 0:
                                                            $ ola_potylice = 1
                                                            $ ola_karty += 1
                                                            jump los_ola67_speedfight61
                                                        else:
                                                            jump los_ola67_speedfight61

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_potylice
                        $ ola_mana -= 7
                        "{i}*Ola próbowała wykonać atak wymierzony w potylicę*{/i}"
                        hide p_potylice
                        jump start_speedfight61

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/potylice.mp3"
                        show p_potylice
                        $ ola_mana -= 7
                        $ luszcz_hp_now -= 10
                        "{i}*Ola wykonuje atak wymierzony w potylicę*{/i}"
                        hide p_potylice

                        jump start_speedfight61
                    else:
                        play sound "audio/sfx/potylice.mp3"
                        show p_potylice
                        $ ola_mana -= 7
                        "{i}*Ola wykonuje atak wymierzony w potylicę*{/i}"
                        show screen luszcz_karty_screen
                        label potylice1_speedfight61:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight61
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz85_speedfight61:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz85_speedfight61
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz85_speedfight61
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz85_speedfight61
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz85_speedfight61
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz85_speedfight61
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz85_speedfight61
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz85_speedfight61
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz85_speedfight61
                                                                            else:
                                                                                jump los_luszcz85_speedfight61

                                        $ ola_shp_now -= 1

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_potylice
                                        jump start_speedfight61
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight61
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz86_speedfight61:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz86_speedfight61
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz86_speedfight61
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz86_speedfight61
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz86_speedfight61
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz86_speedfight61
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz86_speedfight61
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz86_speedfight61
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz86_speedfight61
                                                                            else:
                                                                                jump los_luszcz86_speedfight61

                                        $ luszcz_hp_now -= 10

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_potylice
                                        jump start_speedfight61

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight61
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz87_speedfight61:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz87_speedfight61
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz87_speedfight61
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz87_speedfight61
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz87_speedfight61
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz87_speedfight61
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz87_speedfight61
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz87_speedfight61
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz87_speedfight61
                                                                            else:
                                                                                jump los_luszcz87_speedfight61

                                        $ luszcz_hp_now -= 17
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_potylice
                                        jump start_speedfight61
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump potylice1_speedfight61
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz88_speedfight61:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz88_speedfight61
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz88_speedfight61
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz88_speedfight61
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz88_speedfight61
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz88_speedfight61
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz88_speedfight61
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz88_speedfight61
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz88_speedfight61
                                                                            else:
                                                                                jump los_luszcz88_speedfight61
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_potylice
                                        jump start_speedfight61

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/potylice.mp3"
                                    $ luszcz_hp_now -= 10
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_potylice

                                    jump start_speedfight61
                
                else:
                    if ola_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if ola_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ ola_karty -= 1
                        label los_ola68_speedfight61:
                            if ola_karty == 4:
                                $ ola_potylice = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and ola_skala == 0:
                                    $ ola_skala = 1
                                    $ ola_karty += 1
                                    jump los_ola68_speedfight61
                                else:
                                    if kostka == 2 and ola_steeeeal == 0:
                                        $ ola_steeeeal = 1
                                        $ ola_karty += 1
                                        jump los_ola68_speedfight61
                                    else:
                                        if kostka == 3 and ola_drill == 0:
                                            $ ola_drill = 1
                                            $ ola_karty += 1
                                            jump los_ola68_speedfight61
                                        else:
                                            if kostka == 4 and ola_rece == 0:
                                                $ ola_rece = 1
                                                $ ola_karty += 1
                                                jump los_ola68_speedfight61
                                            else:
                                                if kostka == 5 and ola_stopy == 0:
                                                    $ ola_stopy = 1
                                                    $ ola_karty += 1
                                                    jump los_ola68_speedfight61
                                                else:
                                                    if kostka == 6 and ola_kolano == 0:
                                                        $ ola_kolano = 1
                                                        $ ola_karty += 1
                                                        jump los_ola68_speedfight61
                                                    else:
                                                        if kostka == 7 and ola_brzuch == 0:
                                                            $ ola_brzuch = 1
                                                            $ ola_karty += 1
                                                            jump los_ola68_speedfight61
                                                        else:
                                                            if kostka == 8 and ola_potylice == 0:
                                                                $ ola_potylice = 1
                                                                $ ola_karty += 1
                                                                jump los_ola68_speedfight61
                                                            else:
                                                                jump los_ola68_speedfight61

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_potylice
                            $ ola_mana -= 7
                            "{i}*Ola próbowała wykonać atak wymierzony w potylicę*{/i}"
                            hide p_potylice
                            jump start_speedfight61

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/potylice.mp3"
                            show p_potylice
                            $ ola_mana -= 7
                            $ luszcz_hp_now -= 10
                            "{i}*Ola wykonuje atak wymierzony w potylicę*{/i}"
                            hide p_potylice

                            jump start_speedfight61
                        else:
                            play sound "audio/sfx/potylice.mp3"
                            show p_potylice
                            $ ola_mana -= 7
                            "{i}*Ola wykonuje atak wymierzony w potylicę*{/i}"
                            show screen luszcz_karty_screen
                            label potylice2_speedfight61:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight61
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz95_speedfight61:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz95_speedfight61
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz95_speedfight61
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz95_speedfight61
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz95_speedfight61
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz95_speedfight61
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz95_speedfight61
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz95_speedfight61
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz95_speedfight61
                                                                                else:
                                                                                    jump los_luszcz95_speedfight61

                                            $ ola_shp_now -= 1

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_potylice
                                            jump start_speedfight61
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight61
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz96_speedfight61:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz96_speedfight61
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz96_speedfight61
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz96_speedfight61
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz96_speedfight61
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz96_speedfight61
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz96_speedfight61
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz96_speedfight61
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz96_speedfight61
                                                                                else:
                                                                                    jump los_luszcz96_speedfight61

                                            $ luszcz_hp_now -= 10

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_potylice
                                            jump start_speedfight61

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight61
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz97_speedfight61:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz97_speedfight61
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz97_speedfight61
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz97_speedfight61
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz97_speedfight61
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz97_speedfight61
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz97_speedfight61
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz97_speedfight61
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz97_speedfight61
                                                                                else:
                                                                                    jump los_luszcz97_speedfight61

                                            $ luszcz_hp_now -= 17
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_potylice
                                            jump start_speedfight61
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump potylice2_speedfight61
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz98_speedfight61:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz98_speedfight61
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz98_speedfight61
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz98_speedfight61
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz98_speedfight61
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz98_speedfight61
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz98_speedfight61
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz98_speedfight61
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz98_speedfight61
                                                                                else:
                                                                                    jump los_luszcz98_speedfight61
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_potylice
                                            jump start_speedfight61

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/potylice.mp3"
                                        $ luszcz_hp_now -= 10
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_potylice

                                        jump start_speedfight61

            if ola_brzuch == 1 and ola_mana >= 5:
                if ola_mana == 10:
                    $ ola_karty -= 1
                    label los_ola31_speedfight61:
                        if ola_karty == 4:
                            $ ola_brzuch = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and ola_skala == 0:
                                $ ola_skala = 1
                                $ ola_karty += 1
                                jump los_ola31_speedfight61
                            else:
                                if kostka == 2 and ola_steeeeal == 0:
                                    $ ola_steeeeal = 1
                                    $ ola_karty += 1
                                    jump los_ola31_speedfight61
                                else:
                                    if kostka == 3 and ola_drill == 0:
                                        $ ola_drill = 1
                                        $ ola_karty += 1
                                        jump los_ola31_speedfight61
                                    else:
                                        if kostka == 4 and ola_rece == 0:
                                            $ ola_rece = 1
                                            $ ola_karty += 1
                                            jump los_ola31_speedfight61
                                        else:
                                            if kostka == 5 and ola_stopy == 0:
                                                $ ola_stopy = 1
                                                $ ola_karty += 1
                                                jump los_ola31_speedfight61
                                            else:
                                                if kostka == 6 and ola_kolano == 0:
                                                    $ ola_kolano = 1
                                                    $ ola_karty += 1
                                                    jump los_ola31_speedfight61
                                                else:
                                                    if kostka == 7 and ola_brzuch == 0:
                                                        $ ola_brzuch = 1
                                                        $ ola_karty += 1
                                                        jump los_ola31_speedfight61
                                                    else:
                                                        if kostka == 8 and ola_potylice == 0:
                                                            $ ola_potylice = 1
                                                            $ ola_karty += 1
                                                            jump los_ola31_speedfight61
                                                        else:
                                                            jump los_ola31_speedfight61

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_brzuch
                        $ ola_mana -= 5
                        "{i}*Ola próbowała wykonać atak wymierzony w brzuch*{/i}"
                        hide p_brzuch
                        jump start_speedfight61

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/brzuch.mp3"
                        show p_brzuch
                        $ ola_mana -= 5
                        $ luszcz_hp_now -= 7
                        "{i}*Ola wykonuje atak wymierzony w brzuch*{/i}"
                        hide p_brzuch

                        jump start_speedfight61
                    else:
                        play sound "audio/sfx/brzuch.mp3"
                        show p_brzuch
                        $ ola_mana -= 5
                        "{i}*Ola wykonuje atak wymierzony w brzuch*{/i}"
                        show screen luszcz_karty_screen
                        label brzuch1_speedfight61:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight61
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz41_speedfight61:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz41_speedfight61
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz41_speedfight61
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz41_speedfight61
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz41_speedfight61
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz41_speedfight61
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz41_speedfight61
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz41_speedfight61
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz41_speedfight61
                                                                            else:
                                                                                jump los_luszcz41_speedfight61

                                        $ luszcz_hp_now -= 7

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_brzuch
                                        jump start_speedfight61
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight61
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz42_speedfight61:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz42_speedfight61
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz42_speedfight61
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz42_speedfight61
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz42_speedfight61
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz42_speedfight61
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz42_speedfight61
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz42_speedfight61
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz42_speedfight61
                                                                            else:
                                                                                jump los_luszcz42_speedfight61

                                        $ luszcz_hp_now -= 11

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_brzuch
                                        jump start_speedfight61

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight61
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz43_speedfight61:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz43_speedfight61
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz43_speedfight61
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz43_speedfight61
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz43_speedfight61
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz43_speedfight61
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz43_speedfight61
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz43_speedfight61
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz43_speedfight61
                                                                            else:
                                                                                jump los_luszcz43_speedfight61
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_brzuch
                                        jump start_speedfight61
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump brzuch1_speedfight61
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz44_speedfight61:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz44_speedfight61
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz44_speedfight61
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz44_speedfight61
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz44_speedfight61
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz44_speedfight61
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz44_speedfight61
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz44_speedfight61
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz44_speedfight61
                                                                            else:
                                                                                jump los_luszcz44_speedfight61

                                        $ ola_shp_now -= 10
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_brzuch
                                        jump start_speedfight61

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/brzuch.mp3"
                                    $ luszcz_hp_now -= 7
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_brzuch

                                    jump start_speedfight61
                
                else:
                    if ola_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if ola_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ ola_karty -= 1
                        label los_ola32_speedfight61:
                            if ola_karty == 4:
                                $ ola_brzuch = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and ola_skala == 0:
                                    $ ola_skala = 1
                                    $ ola_karty += 1
                                    jump los_ola32_speedfight61
                                else:
                                    if kostka == 2 and ola_steeeeal == 0:
                                        $ ola_steeeeal = 1
                                        $ ola_karty += 1
                                        jump los_ola32_speedfight61
                                    else:
                                        if kostka == 3 and ola_drill == 0:
                                            $ ola_drill = 1
                                            $ ola_karty += 1
                                            jump los_ola32_speedfight61
                                        else:
                                            if kostka == 4 and ola_rece == 0:
                                                $ ola_rece = 1
                                                $ ola_karty += 1
                                                jump los_ola32_speedfight61
                                            else:
                                                if kostka == 5 and ola_stopy == 0:
                                                    $ ola_stopy = 1
                                                    $ ola_karty += 1
                                                    jump los_ola32_speedfight61
                                                else:
                                                    if kostka == 6 and ola_kolano == 0:
                                                        $ ola_kolano = 1
                                                        $ ola_karty += 1
                                                        jump los_ola32_speedfight61
                                                    else:
                                                        if kostka == 7 and ola_brzuch == 0:
                                                            $ ola_brzuch = 1
                                                            $ ola_karty += 1
                                                            jump los_ola32_speedfight61
                                                        else:
                                                            if kostka == 8 and ola_potylice == 0:
                                                                $ ola_potylice = 1
                                                                $ ola_karty += 1
                                                                jump los_ola32_speedfight61
                                                            else:
                                                                jump los_ola32_speedfight61

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_brzuch
                            $ ola_mana -= 5
                            "{i}*Ola próbowała wykonać atak wymierzony w brzuch*{/i}"
                            hide p_brzuch
                            jump start_speedfight61

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/brzuch.mp3"
                            show p_brzuch
                            $ ola_mana -= 5
                            $ luszcz_hp_now -= 7
                            "{i}*Ola wykonuje atak wymierzony w brzuch*{/i}"
                            hide p_brzuch

                            jump start_speedfight61
                        else:
                            play sound "audio/sfx/brzuch.mp3"
                            show p_brzuch
                            $ ola_mana -= 5
                            "{i}*Ola wykonuje atak wymierzony w brzuch*{/i}"
                            show screen luszcz_karty_screen
                            label brzuch2_speedfight61:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight61
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz51_speedfight61:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz51_speedfight61
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz51_speedfight61
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz51_speedfight61
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz51_speedfight61
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz51_speedfight61
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz51_speedfight61
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz51_speedfight61
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz51_speedfight61
                                                                                else:
                                                                                    jump los_luszcz51_speedfight61

                                            $ luszcz_hp_now -= 7

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_brzuch
                                            jump start_speedfight61
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight61
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz52_speedfight61:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz52_speedfight61
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz52_speedfight61
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz52_speedfight61
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz52_speedfight61
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz52_speedfight61
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz52_speedfight61
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz52_speedfight61
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz52_speedfight61
                                                                                else:
                                                                                    jump los_luszcz52_speedfight61

                                            $ luszcz_hp_now -= 11

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_brzuch
                                            jump start_speedfight61

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight61
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz53_speedfight61:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz53_speedfight61
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz53_speedfight61
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz53_speedfight61
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz53_speedfight61
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz53_speedfight61
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz53_speedfight61
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz53_speedfight61
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz53_speedfight61
                                                                                else:
                                                                                    jump los_luszcz53_speedfight61
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_brzuch
                                            jump start_speedfight61
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump brzuch2_speedfight61
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz54_speedfight61:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz54_speedfight61
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz54_speedfight61
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz54_speedfight61
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz54_speedfight61
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz54_speedfight61
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz54_speedfight61
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz54_speedfight61
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz54_speedfight61
                                                                                else:
                                                                                    jump los_luszcz54_speedfight61

                                            $ ola_shp_now -= 10
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_brzuch
                                            jump start_speedfight61

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/brzuch.mp3"
                                        $ luszcz_hp_now -= 7
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_brzuch

                                        jump start_speedfight61

            if ola_rece == 1 and ola_mana >= 8 and ola_shp_now + 6 <= ola_shp:
                if ola_mana == 10:
                    $ ola_karty -= 1
                    label los_ola6_speedfight61:
                        if ola_karty == 4:
                            $ ola_rece = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and ola_skala == 0:
                                $ ola_skala = 1
                                $ ola_karty += 1
                                jump los_ola6_speedfight61
                            else:
                                if kostka == 2 and ola_steeeeal == 0:
                                    $ ola_steeeeal = 1
                                    $ ola_karty += 1
                                    jump los_ola6_speedfight61
                                else:
                                    if kostka == 3 and ola_drill == 0:
                                        $ ola_drill = 1
                                        $ ola_karty += 1
                                        jump los_ola6_speedfight61
                                    else:
                                        if kostka == 4 and ola_rece == 0:
                                            $ ola_rece = 1
                                            $ ola_karty += 1
                                            jump los_ola6_speedfight61
                                        else:
                                            if kostka == 5 and ola_stopy == 0:
                                                $ ola_stopy = 1
                                                $ ola_karty += 1
                                                jump los_ola6_speedfight61
                                            else:
                                                if kostka == 6 and ola_kolano == 0:
                                                    $ ola_kolano = 1
                                                    $ ola_karty += 1
                                                    jump los_ola6_speedfight61
                                                else:
                                                    if kostka == 7 and ola_brzuch == 0:
                                                        $ ola_brzuch = 1
                                                        $ ola_karty += 1
                                                        jump los_ola6_speedfight61
                                                    else:
                                                        if kostka == 8 and ola_potylice == 0:
                                                            $ ola_potylice = 1
                                                            $ ola_karty += 1
                                                            jump los_ola6_speedfight61
                                                        else:
                                                            jump los_ola6_speedfight61

                    if ola_shp_now + 4 > ola_shp:
                        $ ola_shp_now = ola_shp
                    else:
                        $ ola_shp_now += 4
                    $ ola_mana -= 8
                    play sound "audio/sfx/heal.mp3"
                    show p_rece
                    "{i}*Ola użyła umięjetności ”Ręce, które leczą”*{/i}"
                    hide p_rece
                    jump start_speedfight61
                
                else:
                    if ola_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if ola_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ ola_karty -= 1
                        label los_ola7_speedfight61:
                            if ola_karty == 4:
                                $ ola_rece = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and ola_skala == 0:
                                    $ ola_skala = 1
                                    $ ola_karty += 1
                                    jump los_ola7_speedfight61
                                else:
                                    if kostka == 2 and ola_steeeeal == 0:
                                        $ ola_steeeeal = 1
                                        $ ola_karty += 1
                                        jump los_ola7_speedfight61
                                    else:
                                        if kostka == 3 and ola_drill == 0:
                                            $ ola_drill = 1
                                            $ ola_karty += 1
                                            jump los_ola7_speedfight61
                                        else:
                                            if kostka == 4 and ola_rece == 0:
                                                $ ola_rece = 1
                                                $ ola_karty += 1
                                                jump los_ola7_speedfight61
                                            else:
                                                if kostka == 5 and ola_stopy == 0:
                                                    $ ola_stopy = 1
                                                    $ ola_karty += 1
                                                    jump los_ola7_speedfight61
                                                else:
                                                    if kostka == 6 and ola_kolano == 0:
                                                        $ ola_kolano = 1
                                                        $ ola_karty += 1
                                                        jump los_ola7_speedfight61
                                                    else:
                                                        if kostka == 7 and ola_brzuch == 0:
                                                            $ ola_brzuch = 1
                                                            $ ola_karty += 1
                                                            jump los_ola7_speedfight61
                                                        else:
                                                            if kostka == 8 and ola_potylice == 0:
                                                                $ ola_potylice = 1
                                                                $ ola_karty += 1
                                                                jump los_ola7_speedfight61
                                                            else:
                                                                jump los_ola7_speedfight61
                        if ola_shp_now + 4 > ola_shp:
                            $ ola_shp_now = ola_shp
                        else:
                            $ ola_shp_now += 4
                        $ ola_mana -= 8
                        play sound "audio/sfx/heal.mp3"
                        show p_rece
                        "{i}*Ola użyła umięjetności ”Ręce, które leczą”*{/i}"
                        hide p_rece
                        jump start_speedfight61

            if ola_kolano == 1 and ola_mana >= 3:
                if ola_mana == 10:
                    $ ola_karty -= 1
                    label los_ola26_speedfight61:
                        if ola_karty == 4:
                            $ ola_kolano = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and ola_skala == 0:
                                $ ola_skala = 1
                                $ ola_karty += 1
                                jump los_ola26_speedfight61
                            else:
                                if kostka == 2 and ola_steeeeal == 0:
                                    $ ola_steeeeal = 1
                                    $ ola_karty += 1
                                    jump los_ola26_speedfight61
                                else:
                                    if kostka == 3 and ola_drill == 0:
                                        $ ola_drill = 1
                                        $ ola_karty += 1
                                        jump los_ola26_speedfight61
                                    else:
                                        if kostka == 4 and ola_rece == 0:
                                            $ ola_rece = 1
                                            $ ola_karty += 1
                                            jump los_ola26_speedfight61
                                        else:
                                            if kostka == 5 and ola_stopy == 0:
                                                $ ola_stopy = 1
                                                $ ola_karty += 1
                                                jump los_ola26_speedfight61
                                            else:
                                                if kostka == 6 and ola_kolano == 0:
                                                    $ ola_kolano = 1
                                                    $ ola_karty += 1
                                                    jump los_ola26_speedfight61
                                                else:
                                                    if kostka == 7 and ola_brzuch == 0:
                                                        $ ola_brzuch = 1
                                                        $ ola_karty += 1
                                                        jump los_ola26_speedfight61
                                                    else:
                                                        if kostka == 8 and ola_potylice == 0:
                                                            $ ola_potylice = 1
                                                            $ ola_karty += 1
                                                            jump los_ola26_speedfight61
                                                        else:
                                                            jump los_ola26_speedfight61

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_kolano
                        $ ola_mana -= 3
                        "{i}*Ola próbowała wykonać atak wymierzony w kolano*{/i}"
                        hide p_kolano
                        jump start_speedfight61

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/kolano.mp3"
                        show p_kolano
                        $ ola_mana -= 3
                        $ luszcz_hp_now -= 4
                        "{i}*Ola wykonuje atak wymierzony w kolano*{/i}"
                        hide p_kolano

                        jump start_speedfight61
                    else:
                        play sound "audio/sfx/kolano.mp3"
                        show p_kolano
                        $ ola_mana -= 3
                        "{i}*Ola wykonuje atak wymierzony w kolano*{/i}"
                        show screen luszcz_karty_screen
                        label kolano1_speedfight61:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight61
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz103_speedfight61:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz103_speedfight61
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz103_speedfight61
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz103_speedfight61
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz103_speedfight61
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz103_speedfight61
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz103_speedfight61
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz103_speedfight61
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz103_speedfight61
                                                                            else:
                                                                                jump los_luszcz103_speedfight61

                                        $ luszcz_hp_now -= 5

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_kolano
                                        jump start_speedfight61
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight61
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz104_speedfight61:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz104_speedfight61
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz104_speedfight61
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz104_speedfight61
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz104_speedfight61
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz104_speedfight61
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz104_speedfight61
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz104_speedfight61
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz104_speedfight61
                                                                            else:
                                                                                jump los_luszcz104_speedfight61

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_kolano
                                        jump start_speedfight61

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight61
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz105_speedfight61:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz105_speedfight61
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz105_speedfight61
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz105_speedfight61
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz105_speedfight61
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz105_speedfight61
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz105_speedfight61
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz105_speedfight61
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz105_speedfight61
                                                                            else:
                                                                                jump los_luszcz105_speedfight61

                                        $ ola_shp_now -= 7
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_kolano
                                        jump start_speedfight61
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump kolano1_speedfight61
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz106_speedfight61:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz106_speedfight61
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz106_speedfight61
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz106_speedfight61
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz106_speedfight61
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz106_speedfight61
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz106_speedfight61
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz106_speedfight61
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz106_speedfight61
                                                                            else:
                                                                                jump los_luszcz106_speedfight61

                                        $ luszcz_hp_now -= 4
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_kolano
                                        jump start_speedfight61

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/kolano.mp3"
                                    $ luszcz_hp_now -= 4
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_kolano

                                    jump start_speedfight61
                
                else:
                    if ola_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if ola_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ ola_karty -= 1
                        label los_ola27_speedfight61:
                            if ola_karty == 4:
                                $ ola_kolano = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and ola_skala == 0:
                                    $ ola_skala = 1
                                    $ ola_karty += 1
                                    jump los_ola27_speedfight61
                                else:
                                    if kostka == 2 and ola_steeeeal == 0:
                                        $ ola_steeeeal = 1
                                        $ ola_karty += 1
                                        jump los_ola27_speedfight61
                                    else:
                                        if kostka == 3 and ola_drill == 0:
                                            $ ola_drill = 1
                                            $ ola_karty += 1
                                            jump los_ola27_speedfight61
                                        else:
                                            if kostka == 4 and ola_rece == 0:
                                                $ ola_rece = 1
                                                $ ola_karty += 1
                                                jump los_ola27_speedfight61
                                            else:
                                                if kostka == 5 and ola_stopy == 0:
                                                    $ ola_stopy = 1
                                                    $ ola_karty += 1
                                                    jump los_ola27_speedfight61
                                                else:
                                                    if kostka == 6 and ola_kolano == 0:
                                                        $ ola_kolano = 1
                                                        $ ola_karty += 1
                                                        jump los_ola27_speedfight61
                                                    else:
                                                        if kostka == 7 and ola_brzuch == 0:
                                                            $ ola_brzuch = 1
                                                            $ ola_karty += 1
                                                            jump los_ola27_speedfight61
                                                        else:
                                                            if kostka == 8 and ola_potylice == 0:
                                                                $ ola_potylice = 1
                                                                $ ola_karty += 1
                                                                jump los_ola27_speedfight61
                                                            else:
                                                                jump los_ola27_speedfight61

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_kolano
                            $ ola_mana -= 3
                            "{i}*Ola próbowała wykonać atak wymierzony w kolano*{/i}"
                            hide p_kolano
                            jump start_speedfight61

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/kolano.mp3"
                            show p_kolano
                            $ ola_mana -= 3
                            $ luszcz_hp_now -= 4
                            "{i}*Ola wykonuje atak wymierzony w kolano*{/i}"
                            hide p_kolano

                            jump start_speedfight61
                        else:
                            play sound "audio/sfx/kolano.mp3"
                            show p_kolano
                            $ ola_mana -= 3
                            "{i}*Ola wykonuje atak wymierzony w kolano*{/i}"
                            show screen luszcz_karty_screen
                            label kolano2_speedfight61:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight61
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz30_speedfight61:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz30_speedfight61
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz30_speedfight61
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz30_speedfight61
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz30_speedfight61
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz30_speedfight61
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz30_speedfight61
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz30_speedfight61
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz30_speedfight61
                                                                                else:
                                                                                    jump los_luszcz30_speedfight61

                                            $ luszcz_hp_now -= 5

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_kolano
                                            jump start_speedfight61
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight61
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz31_speedfight61:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz31_speedfight61
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz31_speedfight61
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz31_speedfight61
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz31_speedfight61
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz31_speedfight61
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz31_speedfight61
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz31_speedfight61
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz31_speedfight61
                                                                                else:
                                                                                    jump los_luszcz31_speedfight61

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_kolano
                                            jump start_speedfight61

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight61
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz32_speedfight61:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz32_speedfight61
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz32_speedfight61
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz32_speedfight61
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz32_speedfight61
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz32_speedfight61
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz32_speedfight61
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz32_speedfight61
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz32_speedfight61
                                                                                else:
                                                                                    jump los_luszcz32_speedfight61

                                            $ ola_shp_now -= 7
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_kolano
                                            jump start_speedfight61
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump kolano2_speedfight61
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz33_speedfight61:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz33_speedfight61
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz33_speedfight61
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz33_speedfight61
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz33_speedfight61
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz33_speedfight61
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz33_speedfight61
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz33_speedfight61
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz33_speedfight61
                                                                                else:
                                                                                    jump los_luszcz33_speedfight61

                                            $ luszcz_hp_now -= 4
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_kolano
                                            jump start_speedfight61

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/kolano.mp3"
                                        $ luszcz_hp_now -= 4
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_kolano

                                        jump start_speedfight61

            if ola_steeeeal == 1 and ola_mana >= 3 and luszcz_mana >= 2:
                if ola_mana == 10:
                    $ ola_karty -= 1
                    label los_ola4_speedfight61:
                        if ola_karty == 4:
                            $ ola_steeeeal = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and ola_skala == 0:
                                $ ola_skala = 1
                                $ ola_karty += 1
                                jump los_ola4_speedfight61
                            else:
                                if kostka == 2 and ola_steeeeal == 0:
                                    $ ola_steeeeal = 1
                                    $ ola_karty += 1
                                    jump los_ola4_speedfight61
                                else:
                                    if kostka == 3 and ola_drill == 0:
                                        $ ola_drill = 1
                                        $ ola_karty += 1
                                        jump los_ola4_speedfight61
                                    else:
                                        if kostka == 4 and ola_rece == 0:
                                            $ ola_rece = 1
                                            $ ola_karty += 1
                                            jump los_ola4_speedfight61
                                        else:
                                            if kostka == 5 and ola_stopy == 0:
                                                $ ola_stopy = 1
                                                $ ola_karty += 1
                                                jump los_ola4_speedfight61
                                            else:
                                                if kostka == 6 and ola_kolano == 0:
                                                    $ ola_kolano = 1
                                                    $ ola_karty += 1
                                                    jump los_ola4_speedfight61
                                                else:
                                                    if kostka == 7 and ola_brzuch == 0:
                                                        $ ola_brzuch = 1
                                                        $ ola_karty += 1
                                                        jump los_ola4_speedfight61
                                                    else:
                                                        if kostka == 8 and ola_potylice == 0:
                                                            $ ola_potylice = 1
                                                            $ ola_karty += 1
                                                            jump los_ola4_speedfight61
                                                        else:
                                                            jump los_ola4_speedfight61

                    if ola_mana + luszcz_mana // 2 <= 10:
                        $ ola_mana = ola_mana + luszcz_mana // 2
                    else:
                        $ ola_mana = 10
                    
                    $ luszcz_mana = luszcz_mana // 2
                    $ ola_mana -= 3
                    play sound "audio/sfx/steal.mp3"
                    show p_steeeeal
                    "{i}*Ola użyła umięjetności ”Steeeeal”*{/i}"
                    hide p_steeeeal
                    jump start_speedfight61
                
                else:
                    if ola_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if ola_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ ola_karty -= 1
                        label los_ola5_speedfight61:
                            if ola_karty == 4:
                                $ ola_steeeeal = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and ola_skala == 0:
                                    $ ola_skala = 1
                                    $ ola_karty += 1
                                    jump los_ola5_speedfight61
                                else:
                                    if kostka == 2 and ola_steeeeal == 0:
                                        $ ola_steeeeal = 1
                                        $ ola_karty += 1
                                        jump los_ola5_speedfight61
                                    else:
                                        if kostka == 3 and ola_drill == 0:
                                            $ ola_drill = 1
                                            $ ola_karty += 1
                                            jump los_ola5_speedfight61
                                        else:
                                            if kostka == 4 and ola_rece == 0:
                                                $ ola_rece = 1
                                                $ ola_karty += 1
                                                jump los_ola5_speedfight61
                                            else:
                                                if kostka == 5 and ola_stopy == 0:
                                                    $ ola_stopy = 1
                                                    $ ola_karty += 1
                                                    jump los_ola5_speedfight61
                                                else:
                                                    if kostka == 6 and ola_kolano == 0:
                                                        $ ola_kolano = 1
                                                        $ ola_karty += 1
                                                        jump los_ola5_speedfight61
                                                    else:
                                                        if kostka == 7 and ola_brzuch == 0:
                                                            $ ola_brzuch = 1
                                                            $ ola_karty += 1
                                                            jump los_ola5_speedfight61
                                                        else:
                                                            if kostka == 8 and ola_potylice == 0:
                                                                $ ola_potylice = 1
                                                                $ ola_karty += 1
                                                                jump los_ola5_speedfight61
                                                            else:
                                                                jump los_ola5_speedfight61
                        if ola_mana + luszcz_mana // 2 <= 10:
                            $ ola_mana = ola_mana + luszcz_mana // 2
                        else:
                            $ ola_mana = 10
                        
                        $ luszcz_mana = luszcz_mana // 2
                        $ ola_mana -= 3
                        play sound "audio/sfx/steal.mp3"
                        show p_steeeeal
                        "{i}*Ola użyła umięjetności ”Steeeeal”*{/i}"
                        hide p_steeeeal
                        jump start_speedfight61
            
            if ola_stopy == 1 and ola_mana >= 1:
                if ola_mana == 10:
                    $ ola_karty -= 1
                    label los_ola8_speedfight61:
                        if ola_karty == 4:
                            $ ola_stopy = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and ola_skala == 0:
                                $ ola_skala = 1
                                $ ola_karty += 1
                                jump los_ola8_speedfight61
                            else:
                                if kostka == 2 and ola_steeeeal == 0:
                                    $ ola_steeeeal = 1
                                    $ ola_karty += 1
                                    jump los_ola8_speedfight61
                                else:
                                    if kostka == 3 and ola_drill == 0:
                                        $ ola_drill = 1
                                        $ ola_karty += 1
                                        jump los_ola8_speedfight61
                                    else:
                                        if kostka == 4 and ola_rece == 0:
                                            $ ola_rece = 1
                                            $ ola_karty += 1
                                            jump los_ola8_speedfight61
                                        else:
                                            if kostka == 5 and ola_stopy == 0:
                                                $ ola_stopy = 1
                                                $ ola_karty += 1
                                                jump los_ola8_speedfight61
                                            else:
                                                if kostka == 6 and ola_kolano == 0:
                                                    $ ola_kolano = 1
                                                    $ ola_karty += 1
                                                    jump los_ola8_speedfight61
                                                else:
                                                    if kostka == 7 and ola_brzuch == 0:
                                                        $ ola_brzuch = 1
                                                        $ ola_karty += 1
                                                        jump los_ola8_speedfight61
                                                    else:
                                                        if kostka == 8 and ola_potylice == 0:
                                                            $ ola_potylice = 1
                                                            $ ola_karty += 1
                                                            jump los_ola8_speedfight61
                                                        else:
                                                            jump los_ola8_speedfight61

                    if luszcz_tarcza > 0:
                        play sound "audio/sfx/shield.mp3"
                        show p_stopy
                        $ ola_mana -= 1
                        "{i}*Ola próbowała wykonać atak wymierzony w stopy*{/i}"
                        hide p_stopy
                        jump start_speedfight61

                    if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                        play sound "audio/sfx/stopy.mp3"
                        show p_stopy
                        $ ola_mana -= 1
                        $ luszcz_hp_now -= 1
                        "{i}*Ola wykonuje atak wymierzony w stopy*{/i}"
                        hide p_stopy

                        jump start_speedfight61
                    else:
                        play sound "audio/sfx/stopy.mp3"
                        show p_stopy
                        $ ola_mana -= 1
                        "{i}*Ola wykonuje atak wymierzony w stopy*{/i}"
                        show screen luszcz_karty_screen
                        label stopy1_speedfight61:
                            menu:
                                "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                    if luszcz_mana < 1:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight61
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz9_speedfight61:
                                            if luszcz_karty == 4:
                                                $ luszcz_stopy = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz9_speedfight61
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz9_speedfight61
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz9_speedfight61
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz9_speedfight61
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz9_speedfight61
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz9_speedfight61
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz9_speedfight61
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz9_speedfight61
                                                                            else:
                                                                                jump los_luszcz9_speedfight61

                                        play sound "audio/sfx/stopy.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_stopy
                                        $ luszcz_mana -= 1
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                        hide l_stopy
                                        hide p_stopy
                                        jump start_speedfight61
                                
                                "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                    if luszcz_mana < 3:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight61
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz10_speedfight61:
                                            if luszcz_karty == 4:
                                                $ luszcz_kolano = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz10_speedfight61
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz10_speedfight61
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz10_speedfight61
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz10_speedfight61
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz10_speedfight61
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz10_speedfight61
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz10_speedfight61
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz10_speedfight61
                                                                            else:
                                                                                jump los_luszcz10_speedfight61

                                        $ ola_shp_now -= 4

                                        play sound "audio/sfx/kolano.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_kolano
                                        $ luszcz_mana -= 3
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                        hide l_kolano
                                        hide p_stopy
                                        jump start_speedfight61

                                "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                    if luszcz_mana < 5:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight61
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz11_speedfight61:
                                            if luszcz_karty == 4:
                                                $ luszcz_brzuch = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz11_speedfight61
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz11_speedfight61
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz11_speedfight61
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz11_speedfight61
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz11_speedfight61
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz11_speedfight61
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz11_speedfight61
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz11_speedfight61
                                                                            else:
                                                                                jump los_luszcz11_speedfight61

                                        $ luszcz_hp_now -= 1
                                        
                                        play sound "audio/sfx/brzuch.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_brzuch
                                        $ luszcz_mana -= 5
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                        hide l_brzuch
                                        hide p_stopy
                                        jump start_speedfight61
                                
                                "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                    if luszcz_mana < 7:
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie masz wystarczajaco many*{/i}"
                                        show screen luszcz_karty_screen
                                        jump stopy1_speedfight61
                                    else:
                                        $ luszcz_karty -= 1
                                        label los_luszcz12_speedfight61:
                                            if luszcz_karty == 4:
                                                $ luszcz_potylice = 0
                                            else:
                                                $ kostka = renpy.random.randint(1, 8)
                                                if kostka == 1 and luszcz_skala == 0:
                                                    $ luszcz_skala = 1
                                                    $ luszcz_karty += 1
                                                    jump los_luszcz12_speedfight61
                                                else:
                                                    if kostka == 2 and luszcz_steeeeal == 0:
                                                        $ luszcz_steeeeal = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz12_speedfight61
                                                    else:
                                                        if kostka == 3 and luszcz_drill == 0:
                                                            $ luszcz_drill = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz12_speedfight61
                                                        else:
                                                            if kostka == 4 and luszcz_rece == 0:
                                                                $ luszcz_rece = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz12_speedfight61
                                                            else:
                                                                if kostka == 5 and luszcz_stopy == 0:
                                                                    $ luszcz_stopy = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz12_speedfight61
                                                                else:
                                                                    if kostka == 6 and luszcz_kolano == 0:
                                                                        $ luszcz_kolano = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz12_speedfight61
                                                                    else:
                                                                        if kostka == 7 and luszcz_brzuch == 0:
                                                                            $ luszcz_brzuch = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz12_speedfight61
                                                                        else:
                                                                            if kostka == 8 and luszcz_potylice == 0:
                                                                                $ luszcz_potylice = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz12_speedfight61
                                                                            else:
                                                                                jump los_luszcz12_speedfight61

                                        $ luszcz_hp_now -= 11
                                        
                                        play sound "audio/sfx/potylice.mp3"
                                        hide screen luszcz_karty_screen
                                        show l_potylice
                                        $ luszcz_mana -= 7
                                        "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                        hide l_potylice
                                        hide p_stopy
                                        jump start_speedfight61

                                "{b}Nic nie rób.{/b}":
                                    play sound "audio/sfx/stopy.mp3"
                                    $ luszcz_hp_now -= 1
                                    hide screen luszcz_karty_screen
                                    "{i}*Nie kontrujesz ataku*{/i}"
                                    hide p_stopy

                                    jump start_speedfight61
                
                else:
                    if ola_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if ola_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ ola_karty -= 1
                        label los_ola9_speedfight61:
                            if ola_karty == 4:
                                $ ola_stopy = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and ola_skala == 0:
                                    $ ola_skala = 1
                                    $ ola_karty += 1
                                    jump los_ola9_speedfight61
                                else:
                                    if kostka == 2 and ola_steeeeal == 0:
                                        $ ola_steeeeal = 1
                                        $ ola_karty += 1
                                        jump los_ola9_speedfight61
                                    else:
                                        if kostka == 3 and ola_drill == 0:
                                            $ ola_drill = 1
                                            $ ola_karty += 1
                                            jump los_ola9_speedfight61
                                        else:
                                            if kostka == 4 and ola_rece == 0:
                                                $ ola_rece = 1
                                                $ ola_karty += 1
                                                jump los_ola9_speedfight61
                                            else:
                                                if kostka == 5 and ola_stopy == 0:
                                                    $ ola_stopy = 1
                                                    $ ola_karty += 1
                                                    jump los_ola9_speedfight61
                                                else:
                                                    if kostka == 6 and ola_kolano == 0:
                                                        $ ola_kolano = 1
                                                        $ ola_karty += 1
                                                        jump los_ola9_speedfight61
                                                    else:
                                                        if kostka == 7 and ola_brzuch == 0:
                                                            $ ola_brzuch = 1
                                                            $ ola_karty += 1
                                                            jump los_ola9_speedfight61
                                                        else:
                                                            if kostka == 8 and ola_potylice == 0:
                                                                $ ola_potylice = 1
                                                                $ ola_karty += 1
                                                                jump los_ola9_speedfight61
                                                            else:
                                                                jump los_ola9_speedfight61

                        if luszcz_tarcza > 0:
                            play sound "audio/sfx/shield.mp3"
                            show p_stopy
                            $ ola_mana -= 1
                            "{i}*Ola próbowała wykonać atak wymierzony w stopy*{/i}"
                            hide p_stopy
                            jump start_speedfight61

                        if luszcz_stopy == 0 and luszcz_kolano == 0 and luszcz_brzuch == 0 and luszcz_potylice == 0:
                            play sound "audio/sfx/stopy.mp3"
                            show p_stopy
                            $ ola_mana -= 1
                            $ luszcz_hp_now -= 1
                            "{i}*Ola wykonuje atak wymierzony w stopy*{/i}"
                            hide p_stopy

                            jump start_speedfight61
                        else:
                            play sound "audio/sfx/stopy.mp3"
                            show p_stopy
                            $ ola_mana -= 1
                            "{i}*Ola wykonuje atak wymierzony w stopy*{/i}"
                            show screen luszcz_karty_screen
                            label stopy2_speedfight61:
                                menu:
                                    "{b}Skontruj atakiem wymierzonym w stopy (1){/b}" if luszcz_stopy == 1:
                                        if luszcz_mana < 1:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight61
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz13_speedfight61:
                                                if luszcz_karty == 4:
                                                    $ luszcz_stopy = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz13_speedfight61
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz13_speedfight61
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz13_speedfight61
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz13_speedfight61
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz13_speedfight61
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz13_speedfight61
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz13_speedfight61
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz13_speedfight61
                                                                                else:
                                                                                    jump los_luszcz13_speedfight61

                                            play sound "audio/sfx/stopy.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_stopy
                                            $ luszcz_mana -= 1
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w stopy*{/i}"
                                            hide l_stopy
                                            hide p_stopy
                                            jump start_speedfight61
                                    
                                    "{b}Skontruj atakiem wymierzonym w kolano (3){/b}" if luszcz_kolano == 1:
                                        if luszcz_mana < 3:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight61
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz14_speedfight61:
                                                if luszcz_karty == 4:
                                                    $ luszcz_kolano = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz14_speedfight61
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz14_speedfight61
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz14_speedfight61
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz14_speedfight61
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz14_speedfight61
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz14_speedfight61
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz14_speedfight61
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz14_speedfight61
                                                                                else:
                                                                                    jump los_luszcz14_speedfight61

                                            $ ola_shp_now -= 4

                                            play sound "audio/sfx/kolano.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_kolano
                                            $ luszcz_mana -= 3
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w kolano*{/i}"
                                            hide l_kolano
                                            hide p_stopy
                                            jump start_speedfight61

                                    "{b}Skontruj atakiem wymierzonym w brzuch (5){/b}" if luszcz_brzuch == 1:
                                        if luszcz_mana < 5:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight61
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz15_speedfight61:
                                                if luszcz_karty == 4:
                                                    $ luszcz_brzuch = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz15_speedfight61
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz15_speedfight61
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz15_speedfight61
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz15_speedfight61
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz15_speedfight61
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz15_speedfight61
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz15_speedfight61
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz15_speedfight61
                                                                                else:
                                                                                    jump los_luszcz15_speedfight61

                                            $ luszcz_hp_now -= 1
                                            
                                            play sound "audio/sfx/brzuch.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_brzuch
                                            $ luszcz_mana -= 5
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w brzuch*{/i}"
                                            hide l_brzuch
                                            hide p_stopy
                                            jump start_speedfight61
                                    
                                    "{b}Skontruj atakiem wymierzonym w potylicę (7){/b}" if luszcz_potylice == 1:
                                        if luszcz_mana < 7:
                                            hide screen luszcz_karty_screen
                                            "{i}*Nie masz wystarczajaco many*{/i}"
                                            show screen luszcz_karty_screen
                                            jump stopy2_speedfight61
                                        else:
                                            $ luszcz_karty -= 1
                                            label los_luszcz16_speedfight61:
                                                if luszcz_karty == 4:
                                                    $ luszcz_potylice = 0
                                                else:
                                                    $ kostka = renpy.random.randint(1, 8)
                                                    if kostka == 1 and luszcz_skala == 0:
                                                        $ luszcz_skala = 1
                                                        $ luszcz_karty += 1
                                                        jump los_luszcz16_speedfight61
                                                    else:
                                                        if kostka == 2 and luszcz_steeeeal == 0:
                                                            $ luszcz_steeeeal = 1
                                                            $ luszcz_karty += 1
                                                            jump los_luszcz16_speedfight61
                                                        else:
                                                            if kostka == 3 and luszcz_drill == 0:
                                                                $ luszcz_drill = 1
                                                                $ luszcz_karty += 1
                                                                jump los_luszcz16_speedfight61
                                                            else:
                                                                if kostka == 4 and luszcz_rece == 0:
                                                                    $ luszcz_rece = 1
                                                                    $ luszcz_karty += 1
                                                                    jump los_luszcz16_speedfight61
                                                                else:
                                                                    if kostka == 5 and luszcz_stopy == 0:
                                                                        $ luszcz_stopy = 1
                                                                        $ luszcz_karty += 1
                                                                        jump los_luszcz16_speedfight61
                                                                    else:
                                                                        if kostka == 6 and luszcz_kolano == 0:
                                                                            $ luszcz_kolano = 1
                                                                            $ luszcz_karty += 1
                                                                            jump los_luszcz16_speedfight61
                                                                        else:
                                                                            if kostka == 7 and luszcz_brzuch == 0:
                                                                                $ luszcz_brzuch = 1
                                                                                $ luszcz_karty += 1
                                                                                jump los_luszcz16_speedfight61
                                                                            else:
                                                                                if kostka == 8 and luszcz_potylice == 0:
                                                                                    $ luszcz_potylice = 1
                                                                                    $ luszcz_karty += 1
                                                                                    jump los_luszcz16_speedfight61
                                                                                else:
                                                                                    jump los_luszcz16_speedfight61

                                            $ luszcz_hp_now -= 11
                                            
                                            play sound "audio/sfx/potylice.mp3"
                                            hide screen luszcz_karty_screen
                                            show l_potylice
                                            $ luszcz_mana -= 7
                                            "{i}*Łuszcz kontruje go atakiem wymierzonym w potylicę*{/i}"
                                            hide l_potylice
                                            hide p_stopy
                                            jump start_speedfight61

                                    "{b}Nic nie rób.{/b}":
                                        play sound "audio/sfx/stopy.mp3"
                                        $ luszcz_hp_now -= 1
                                        hide screen luszcz_karty_screen
                                        "{i}*Nie kontrujesz ataku*{/i}"
                                        hide p_stopy

                                        jump start_speedfight61

            if ola_skala == 1 and ola_mana >= 4:
                if ola_mana == 10:
                    $ ola_karty -= 1
                    label los_ola2_speedfight61:
                        if ola_karty == 4:
                            $ ola_skala = 0
                        else:
                            $ kostka = renpy.random.randint(1, 8)
                            if kostka == 1 and ola_skala == 0:
                                $ ola_skala = 1
                                $ ola_karty += 1
                                jump los_ola2_speedfight61
                            else:
                                if kostka == 2 and ola_steeeeal == 0:
                                    $ ola_steeeeal = 1
                                    $ ola_karty += 1
                                    jump los_ola2_speedfight61
                                else:
                                    if kostka == 3 and ola_drill == 0:
                                        $ ola_drill = 1
                                        $ ola_karty += 1
                                        jump los_ola2_speedfight61
                                    else:
                                        if kostka == 4 and ola_rece == 0:
                                            $ ola_rece = 1
                                            $ ola_karty += 1
                                            jump los_ola2_speedfight61
                                        else:
                                            if kostka == 5 and ola_stopy == 0:
                                                $ ola_stopy = 1
                                                $ ola_karty += 1
                                                jump los_ola2_speedfight61
                                            else:
                                                if kostka == 6 and ola_kolano == 0:
                                                    $ ola_kolano = 1
                                                    $ ola_karty += 1
                                                    jump los_ola2_speedfight61
                                                else:
                                                    if kostka == 7 and ola_brzuch == 0:
                                                        $ ola_brzuch = 1
                                                        $ ola_karty += 1
                                                        jump los_ola2_speedfight61
                                                    else:
                                                        if kostka == 8 and ola_potylice == 0:
                                                            $ ola_potylice = 1
                                                            $ ola_karty += 1
                                                            jump los_ola2_speedfight61
                                                        else:
                                                            jump los_ola2_speedfight61
                    $ ola_tarcza = 3
                    $ ola_mana -= 4
                    play sound "audio/sfx/shield.mp3"
                    show p_skala
                    "{i}*Ola użyła umięjetności ”Twardy jak Skała”*{/i}"
                    hide p_skala
                    jump start_speedfight61
                
                else:
                    if ola_drill == 1:
                        $ kostka = renpy.random.randint(1, 5)
                    else:
                        if ola_zrodelko == 1:
                            $ kostka = renpy.random.randint(1, 4)
                        else:
                            $ kostka = renpy.random.randint(1, 3)
                    if kostka == 1:
                        $ ola_karty -= 1
                        label los_ola3_speedfight61:
                            if ola_karty == 4:
                                $ ola_skala = 0
                            else:
                                $ kostka = renpy.random.randint(1, 8)
                                if kostka == 1 and ola_skala == 0:
                                    $ ola_skala = 1
                                    $ ola_karty += 1
                                    jump los_ola3_speedfight61
                                else:
                                    if kostka == 2 and ola_steeeeal == 0:
                                        $ ola_steeeeal = 1
                                        $ ola_karty += 1
                                        jump los_ola3_speedfight61
                                    else:
                                        if kostka == 3 and ola_drill == 0:
                                            $ ola_drill = 1
                                            $ ola_karty += 1
                                            jump los_ola3_speedfight61
                                        else:
                                            if kostka == 4 and ola_rece == 0:
                                                $ ola_rece = 1
                                                $ ola_karty += 1
                                                jump los_ola3_speedfight61
                                            else:
                                                if kostka == 5 and ola_stopy == 0:
                                                    $ ola_stopy = 1
                                                    $ ola_karty += 1
                                                    jump los_ola3_speedfight61
                                                else:
                                                    if kostka == 6 and ola_kolano == 0:
                                                        $ ola_kolano = 1
                                                        $ ola_karty += 1
                                                        jump los_ola3_speedfight61
                                                    else:
                                                        if kostka == 7 and ola_brzuch == 0:
                                                            $ ola_brzuch = 1
                                                            $ ola_karty += 1
                                                            jump los_ola3_speedfight61
                                                        else:
                                                            if kostka == 8 and ola_potylice == 0:
                                                                $ ola_potylice = 1
                                                                $ ola_karty += 1
                                                                jump los_ola3_speedfight61
                                                            else:
                                                                jump los_ola3_speedfight61
                        $ ola_tarcza = 3
                        $ ola_mana -= 4
                        play sound "audio/sfx/shield.mp3"
                        show p_skala
                        "{i}*Ola użyła umięjetności ”Twardy jak Skała”*{/i}"
                        hide p_skala
                        jump start_speedfight61

            jump start_speedfight61