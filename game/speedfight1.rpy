label speedfight11_stats:
    default przebranie = 0
    default luszcz_mana = 0
    default luszcz_karty = 0
    default luszcz_zrodelko = 1
    default luszcz_tarcza = 0

    default luszcz_skala = 0
    default luszcz_steeeeal = 0
    default luszcz_drill = 0
    default luszcz_rece = 0
    default luszcz_stopy = 0
    default luszcz_kolano = 0
    default luszcz_brzuch = 0
    default luszcz_potylice = 0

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
        $ akane_shp_now = akane_shp
        $ luszcz_mana = 0
        $ akane_mana = 0
        $ luszcz_zrodelko = 1
        $ akane_zrodelko = 1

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
        if luszcz_hp_now <= 0:
            jump przegranko_speedfight11
        
        if akane_hp_now <= 0:
            jump wygranko_speedfight11
        
        if luszcz_mana < 10:
            $ luszcz_mana += luszcz_zrodelko
        if akane_mana < 10:
            $ akane_mana += akane_zrodelko

        if luszcz_tarcza > 0:
            $ luszcz_tarcza -= 1

        label ruch1_speedfight11:
            menu:
                "{b}Jakiej umiejętnosci użyć?{/b}"

                "{b}Twardy jak Skała (4){/b}" if luszcz_skala == 1:
                    if luszcz_mana < 4:
                        "{i}*Nie masz wystarczajaco many*{/i}"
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
                        "{i}Łuszcz użył umięjetności ”Twardy jak Skała”{/i}"
                        jump end_speedfight11

                "{b}Ręce, które leczą (6){/b}" if luszcz_rece == 1:
                    if luszcz_mana < 6:
                        "{i}*Nie masz wystarczajaco many*{/i}"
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

                        $ luszcz_hp_now += 8
                        $ luszcz_mana -= 6
                        "{i}Łuszcz użył umięjetności ”Ręce, które leczą”{/i}"
                        jump end_speedfight11

                "{b}Steeeeal (3){/b}" if luszcz_steeeeal == 1:
                    if luszcz_mana < 3:
                        "{i}*Nie masz wystarczajaco many*{/i}"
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
                        "{i}Łuszcz użył umięjetności ”Steeeeal”{/i}"
                        jump end_speedfight11

                "{b}Drill, baby, drill (10){/b}" if luszcz_drill == 1:
                    if luszcz_mana < 10:
                        "{i}*Nie masz wystarczajaco many*{/i}"
                        jump ruch1_speedfight11
                    else:
                        $ luszcz_karty -= 1
                        label los_luszcz4_speedfight11:
                            if luszcz_karty == 4:
                                $ luszcz_drill = 0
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
                        "{i}Łuszcz użył umięjetności ”Drill, baby, drill”{/i}"
                        jump end_speedfight11

                "{b}Atak wymierzony w stopy (1){/b}" if luszcz_stopy == 1:
                    if luszcz_mana < 1:
                        "{i}*Nie masz wystarczajaco many*{/i}"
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
                
                "{b}Atak wymierzony w kolano (3){/b}" if luszcz_kolano == 1:
                    if luszcz_mana < 3:
                        "{i}*Nie masz wystarczajaco many*{/i}"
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
                
                "{b}Atak wymierzony w brzuch (5){/b}" if luszcz_brzuch == 1:
                    if luszcz_mana < 5:
                        "{i}*Nie masz wystarczajaco many*{/i}"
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
                
                "{b}Atak wymierzony w potylicę (7){/b}" if luszcz_potylice == 1:
                    if luszcz_mana < 7:
                        "{i}*Nie masz wystarczajaco many*{/i}"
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

                "{b}Czekaj{/b}":
                    jump end_speedfight11

    label end_speedfight11:
        if luszcz_hp_now <= 0:
            jump przegranko_speedfight11
        
        if akane_hp_now <= 0:
            jump wygranko_speedfight11
        
        if akane_tarcza > 0:
            $ akane_tarcza -= 1
        
        label ruch2_speedfight11:
            if akane_drill == 1 and akane_mana == 10:
                $ akane_karty -= 1
                label los_akane1_speedfight11:
                    if akane_karty == 4:
                        $ akane_drill = 0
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
                "{i}Akane użył umięjetności ”Drill, baby, drill”{/i}"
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
                    "{i}Akane użył umięjetności ”Twardy jak Skała”{/i}"
                    jump start_speedfight11
                
                else:
                    $ kostka = renpy.random.randint(1, 4)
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
                        "{i}Akane użył umięjetności ”Twardy jak Skała”{/i}"
                        jump start_speedfight11

            if akane_steeeeal == 1 and akane_mana >= 3:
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
                    "{i}Akane użył umięjetności ”Steeeeal”{/i}"
                    jump start_speedfight11
                
                else:
                    $ kostka = renpy.random.randint(1, 4)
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
                        "{i}Akane użył umięjetności ”Steeeeal”{/i}"
                        jump start_speedfight11
            
            if akane_rece == 1 and akane_mana >= 3 and akane_shp_now + 8 <= akane_shp:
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

                    $ akane_hp_now += 8
                    $ akane_mana -= 6
                    "{i}Akane użył umięjetności ”Ręce, które leczą”{/i}"
                    jump start_speedfight11
                
                else:
                    $ kostka = renpy.random.randint(1, 4)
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
                        $ akane_hp_now += 8
                        $ akane_mana -= 6
                        "{i}Akane użył umięjetności ”Ręce, które leczą”{/i}"
                        jump start_speedfight11

            jump start_speedfight11