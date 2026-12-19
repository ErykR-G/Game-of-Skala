style dmg_text:
    size 13
    color "#dddddd"
    outlines [(1, "#00000080", 0, 0)]


screen cien_stats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value cien_hp_now range cien_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if cien_hp_now/cien_hp > 0.5 else
                        "#ffcc00" if cien_hp_now/cien_hp > 0.2 else
                        "#ff0000"
                    )

                text "[cien_hp_now]/[cien_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [cien_min_attack_now]-[cien_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen zombie1_stats():
    fixed:
        xpos 0.76
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value zombie1_hp_now range zombie1_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if zombie1_hp_now/zombie1_hp > 0.5 else
                        "#ffcc00" if zombie1_hp_now/zombie1_hp > 0.2 else
                        "#ff0000"
                    )

                text "[zombie1_hp_now]/[zombie1_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [zombie1_min_attack_now]-[zombie1_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen all_star_zombie1_stats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value all_star_zombie1_hp_now range all_star_zombie1_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if all_star_zombie1_hp_now/all_star_zombie1_hp > 0.5 else
                        "#ffcc00" if all_star_zombie1_hp_now/all_star_zombie1_hp > 0.2 else
                        "#ff0000"
                    )

                text "[all_star_zombie1_hp_now]/[all_star_zombie1_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [all_star_zombie1_min_attack_now]-[all_star_zombie1_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen zombie2_stats():
    fixed:
        xpos 0.76
        ypos 0.945
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value zombie2_hp_now range zombie2_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if zombie2_hp_now/zombie2_hp > 0.5 else
                        "#ffcc00" if zombie2_hp_now/zombie2_hp > 0.2 else
                        "#ff0000"
                    )

                text "[zombie2_hp_now]/[zombie2_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [zombie2_min_attack_now]-[zombie2_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen zombie3_stats():
    fixed:
        xpos 0.76
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value zombie3_hp_now range zombie3_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if zombie3_hp_now/zombie3_hp > 0.5 else
                        "#ffcc00" if zombie3_hp_now/zombie3_hp > 0.2 else
                        "#ff0000"
                    )

                text "[zombie3_hp_now]/[zombie3_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [zombie3_min_attack_now]-[zombie3_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen all_star_zombie2_stats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value all_star_zombie2_hp_now range all_star_zombie2_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if all_star_zombie2_hp_now/all_star_zombie2_hp > 0.5 else
                        "#ffcc00" if all_star_zombie2_hp_now/all_star_zombie2_hp > 0.2 else
                        "#ff0000"
                    )

                text "[all_star_zombie2_hp_now]/[all_star_zombie2_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [all_star_zombie2_min_attack_now]-[all_star_zombie2_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen newspaper_zombie1_stats():
    fixed:
        xpos 0.76
        ypos 0.945
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value newspaper_zombie1_hp_now range newspaper_zombie1_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if newspaper_zombie1_hp_now/newspaper_zombie1_hp > 0.5 else
                        "#ffcc00" if newspaper_zombie1_hp_now/newspaper_zombie1_hp > 0.2 else
                        "#ff0000"
                    )

                text "[newspaper_zombie1_hp_now]/[newspaper_zombie1_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [newspaper_zombie1_min_attack_now]-[newspaper_zombie1_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen nawrocki_stats():
    fixed:
        xpos 0.76
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value nawrocki_hp_now range nawrocki_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if nawrocki_hp_now/nawrocki_hp > 0.5 else
                        "#ffcc00" if nawrocki_hp_now/nawrocki_hp > 0.2 else
                        "#ff0000"
                    )

                text "[nawrocki_hp_now]/[nawrocki_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [nawrocki_min_attack_now]-[nawrocki_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen krystian_stats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value krystian_hp_now range krystian_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if krystian_hp_now/krystian_hp > 0.5 else
                        "#ffcc00" if krystian_hp_now/krystian_hp > 0.2 else
                        "#ff0000"
                    )

                text "[krystian_hp_now]/[krystian_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [krystian_min_attack_now]-[krystian_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen tusk_stats():
    fixed:
        xpos 0.76
        ypos 0.945
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value tusk_hp_now range tusk_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if tusk_hp_now/tusk_hp > 0.5 else
                        "#ffcc00" if tusk_hp_now/tusk_hp > 0.2 else
                        "#ff0000"
                    )

                text "[tusk_hp_now]/[tusk_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [tusk_min_attack_now]-[tusk_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen delta_stats():
    fixed:
        xpos 0.76
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value delta_hp_now range delta_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if delta_hp_now/delta_hp > 0.5 else
                        "#ffcc00" if delta_hp_now/delta_hp > 0.2 else
                        "#ff0000"
                    )

                text "[delta_hp_now]/[delta_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [delta_min_attack_now]-[delta_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen gamma_stats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value gamma_hp_now range gamma_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if gamma_hp_now/gamma_hp > 0.5 else
                        "#ffcc00" if gamma_hp_now/gamma_hp > 0.2 else
                        "#ff0000"
                    )

                text "[gamma_hp_now]/[gamma_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [gamma_min_attack_now]-[gamma_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen epsilon_stats():
    fixed:
        xpos 0.76
        ypos 0.945
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value epsilon_hp_now range epsilon_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if epsilon_hp_now/epsilon_hp > 0.5 else
                        "#ffcc00" if epsilon_hp_now/epsilon_hp > 0.2 else
                        "#ff0000"
                    )

                text "[epsilon_hp_now]/[epsilon_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [epsilon_min_attack_now]-[epsilon_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen kibol1_stats():
    fixed:
        xpos 0.76
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value kibol1_hp_now range kibol1_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if kibol1_hp_now/kibol1_hp > 0.5 else
                        "#ffcc00" if kibol1_hp_now/kibol1_hp > 0.2 else
                        "#ff0000"
                    )

                text "[kibol1_hp_now]/[kibol1_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [kibol1_min_attack_now]-[kibol1_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen akane_stats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value akane_hp_now range akane_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if akane_hp_now/akane_hp > 0.5 else
                        "#ffcc00" if akane_hp_now/akane_hp > 0.2 else
                        "#ff0000"
                    )

                text "[akane_hp_now]/[akane_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [akane_min_attack_now]-[akane_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen kibol2_stats():
    fixed:
        xpos 0.76
        ypos 0.945
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value kibol2_hp_now range kibol2_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if kibol2_hp_now/kibol2_hp > 0.5 else
                        "#ffcc00" if kibol2_hp_now/kibol2_hp > 0.2 else
                        "#ff0000"
                    )

                text "[kibol2_hp_now]/[kibol2_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [kibol2_min_attack_now]-[kibol2_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen fanatyk_stats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value fanatyk_hp_now range fanatyk_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if fanatyk_hp_now/fanatyk_hp > 0.5 else
                        "#ffcc00" if fanatyk_hp_now/fanatyk_hp > 0.2 else
                        "#ff0000"
                    )

                text "[fanatyk_hp_now]/[fanatyk_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [fanatyk_min_attack_now]-[fanatyk_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen girek_stats():
    fixed:
        xpos 0.76
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value girek_hp_now range girek_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if girek_hp_now/girek_hp > 0.5 else
                        "#ffcc00" if girek_hp_now/girek_hp > 0.2 else
                        "#ff0000"
                    )

                text "[girek_hp_now]/[girek_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [girek_min_attack_now]-[girek_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen urban_zly_stats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value urban_zly_hp_now range urban_zly_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if urban_zly_hp_now/urban_zly_hp > 0.5 else
                        "#ffcc00" if urban_zly_hp_now/urban_zly_hp > 0.2 else
                        "#ff0000"
                    )

                text "[urban_zly_hp_now]/[urban_zly_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [urban_zly_min_attack_now]-[urban_zly_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen jaruzel_stats():
    fixed:
        xpos 0.76
        ypos 0.945
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value jaruzel_hp_now range jaruzel_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if jaruzel_hp_now/jaruzel_hp > 0.5 else
                        "#ffcc00" if jaruzel_hp_now/jaruzel_hp > 0.2 else
                        "#ff0000"
                    )

                text "[jaruzel_hp_now]/[jaruzel_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [jaruzel_min_attack_now]-[jaruzel_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen czarodziej_stats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value czarodziej_hp_now range czarodziej_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if czarodziej_hp_now/czarodziej_hp > 0.5 else
                        "#ffcc00" if czarodziej_hp_now/czarodziej_hp > 0.2 else
                        "#ff0000"
                    )

                text "[czarodziej_hp_now]/[czarodziej_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [czarodziej_min_attack_now]-[czarodziej_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen obama_stats():
    fixed:
        xpos 0.76
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value obama_hp_now range obama_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if obama_hp_now/obama_hp > 0.5 else
                        "#ffcc00" if obama_hp_now/obama_hp > 0.2 else
                        "#ff0000"
                    )

                text "[obama_hp_now]/[obama_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [obama_min_attack_now]-[obama_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen kononowicz_stats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value kononowicz_hp_now range kononowicz_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if kononowicz_hp_now/kononowicz_hp > 0.5 else
                        "#ffcc00" if kononowicz_hp_now/kononowicz_hp > 0.2 else
                        "#ff0000"
                    )

                text "[kononowicz_hp_now]/[kononowicz_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [kononowicz_min_attack_now]-[kononowicz_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen prymon_stats():
    fixed:
        xpos 0.76
        ypos 0.945
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value prymon_hp_now range prymon_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if prymon_hp_now/prymon_hp > 0.5 else
                        "#ffcc00" if prymon_hp_now/prymon_hp > 0.2 else
                        "#ff0000"
                    )

                text "[prymon_hp_now]/[prymon_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [prymon_min_attack_now]-[prymon_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen kartaginczyk1_stats():
    fixed:
        xpos 0.76
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value kartaginczyk1_hp_now range kartaginczyk1_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if kartaginczyk1_hp_now/kartaginczyk1_hp > 0.5 else
                        "#ffcc00" if kartaginczyk1_hp_now/kartaginczyk1_hp > 0.2 else
                        "#ff0000"
                    )

                text "[kartaginczyk1_hp_now]/[kartaginczyk1_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [kartaginczyk1_min_attack_now]-[kartaginczyk1_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen tanya_stats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value tanya_hp_now range tanya_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if tanya_hp_now/tanya_hp > 0.5 else
                        "#ffcc00" if tanya_hp_now/tanya_hp > 0.2 else
                        "#ff0000"
                    )

                text "[tanya_hp_now]/[tanya_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [tanya_min_attack_now]-[tanya_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen kartaginczyk2_stats():
    fixed:
        xpos 0.76
        ypos 0.945
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value kartaginczyk2_hp_now range kartaginczyk2_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if kartaginczyk2_hp_now/kartaginczyk2_hp > 0.5 else
                        "#ffcc00" if kartaginczyk2_hp_now/kartaginczyk2_hp > 0.2 else
                        "#ff0000"
                    )

                text "[kartaginczyk2_hp_now]/[kartaginczyk2_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [kartaginczyk2_min_attack_now]-[kartaginczyk2_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen zul_stats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value zul_hp_now range zul_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if zul_hp_now/zul_hp > 0.5 else
                        "#ffcc00" if zul_hp_now/zul_hp > 0.2 else
                        "#ff0000"
                    )

                text "[zul_hp_now]/[zul_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [zul_min_attack_now]-[zul_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen gnom1_stats():
    fixed:
        xpos 0.76
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value gnom1_hp_now range gnom1_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if gnom1_hp_now/gnom1_hp > 0.5 else
                        "#ffcc00" if gnom1_hp_now/gnom1_hp > 0.2 else
                        "#ff0000"
                    )

                text "[gnom1_hp_now]/[gnom1_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [gnom1_min_attack_now]-[gnom1_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen gnom2_stats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value gnom2_hp_now range gnom2_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if gnom2_hp_now/gnom2_hp > 0.5 else
                        "#ffcc00" if gnom2_hp_now/gnom2_hp > 0.2 else
                        "#ff0000"
                    )

                text "[gnom2_hp_now]/[gnom2_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [gnom2_min_attack_now]-[gnom2_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen gnom3_stats():
    fixed:
        xpos 0.76
        ypos 0.945
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value gnom3_hp_now range gnom3_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if gnom3_hp_now/gnom3_hp > 0.5 else
                        "#ffcc00" if gnom3_hp_now/gnom3_hp > 0.2 else
                        "#ff0000"
                    )

                text "[gnom3_hp_now]/[gnom3_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [gnom3_min_attack_now]-[gnom3_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen all_star_zombie3_stats():
    fixed:
        xpos 0.76
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value all_star_zombie3_hp_now range all_star_zombie3_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if all_star_zombie3_hp_now/all_star_zombie3_hp > 0.5 else
                        "#ffcc00" if all_star_zombie3_hp_now/all_star_zombie3_hp > 0.2 else
                        "#ff0000"
                    )

                text "[all_star_zombie3_hp_now]/[all_star_zombie3_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [all_star_zombie3_min_attack_now]-[all_star_zombie3_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen engineer1_stats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value engineer1_hp_now range engineer1_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if engineer1_hp_now/engineer1_hp > 0.5 else
                        "#ffcc00" if engineer1_hp_now/engineer1_hp > 0.2 else
                        "#ff0000"
                    )

                text "[engineer1_hp_now]/[engineer1_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [engineer1_min_attack_now]-[engineer1_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen newspaper_zombie2_stats():
    fixed:
        xpos 0.76
        ypos 0.945
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value newspaper_zombie2_hp_now range newspaper_zombie2_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if newspaper_zombie2_hp_now/newspaper_zombie2_hp > 0.5 else
                        "#ffcc00" if newspaper_zombie2_hp_now/newspaper_zombie2_hp > 0.2 else
                        "#ff0000"
                    )

                text "[newspaper_zombie2_hp_now]/[newspaper_zombie2_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [newspaper_zombie2_min_attack_now]-[newspaper_zombie2_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen yippee1_stats():
    fixed:
        xpos 0.76
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value yippee1_hp_now range yippee1_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if yippee1_hp_now/yippee1_hp > 0.5 else
                        "#ffcc00" if yippee1_hp_now/yippee1_hp > 0.2 else
                        "#ff0000"
                    )

                text "[yippee1_hp_now]/[yippee1_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [yippee1_min_attack_now]-[yippee1_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen yippee2_stats():
    fixed:
        xpos 0.76
        ypos 0.945
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value yippee2_hp_now range yippee2_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if yippee2_hp_now/yippee2_hp > 0.5 else
                        "#ffcc00" if yippee2_hp_now/yippee2_hp > 0.2 else
                        "#ff0000"
                    )

                text "[yippee2_hp_now]/[yippee2_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [yippee2_min_attack_now]-[yippee2_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen gargantuar1_stats():
    fixed:
        xpos 0.76
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value gargantuar1_hp_now range gargantuar1_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if gargantuar1_hp_now/gargantuar1_hp > 0.5 else
                        "#ffcc00" if gargantuar1_hp_now/gargantuar1_hp > 0.2 else
                        "#ff0000"
                    )

                text "[gargantuar1_hp_now]/[gargantuar1_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [gargantuar1_min_attack_now]-[gargantuar1_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen gargantuar2_stats():
    fixed:
        xpos 0.76
        ypos 0.945
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value gargantuar2_hp_now range gargantuar2_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if gargantuar2_hp_now/gargantuar2_hp > 0.5 else
                        "#ffcc00" if gargantuar2_hp_now/gargantuar2_hp > 0.2 else
                        "#ff0000"
                    )

                text "[gargantuar2_hp_now]/[gargantuar2_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [gargantuar2_min_attack_now]-[gargantuar2_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen policja1_stats():
    fixed:
        xpos 0.76
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value policja1_hp_now range policja1_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if policja1_hp_now/policja1_hp > 0.5 else
                        "#ffcc00" if policja1_hp_now/policja1_hp > 0.2 else
                        "#ff0000"
                    )

                text "[policja1_hp_now]/[policja1_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [policja1_min_attack_now]-[policja1_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen policja2_stats():
    fixed:
        xpos 0.76
        ypos 0.945
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value policja2_hp_now range policja2_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if policja2_hp_now/policja2_hp > 0.5 else
                        "#ffcc00" if policja2_hp_now/policja2_hp > 0.2 else
                        "#ff0000"
                    )

                text "[policja2_hp_now]/[policja2_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [policja2_min_attack_now]-[policja2_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen ram_stats():
    fixed:
        xpos 0.76
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value ram_hp_now range ram_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if ram_hp_now/ram_hp > 0.5 else
                        "#ffcc00" if ram_hp_now/ram_hp > 0.2 else
                        "#ff0000"
                    )

                text "[ram_hp_now]/[ram_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [ram_min_attack_now]-[ram_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen rem_stats():
    fixed:
        xpos 0.76
        ypos 0.945
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value rem_hp_now range rem_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if rem_hp_now/rem_hp > 0.5 else
                        "#ffcc00" if rem_hp_now/rem_hp > 0.2 else
                        "#ff0000"
                    )

                text "[rem_hp_now]/[rem_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [rem_min_attack_now]-[rem_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen emina_stats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value emina_hp_now range emina_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if emina_hp_now/emina_hp > 0.5 else
                        "#ffcc00" if emina_hp_now/emina_hp > 0.2 else
                        "#ff0000"
                    )

                text "[emina_hp_now]/[emina_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [emina_min_attack_now]-[emina_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen czarny_stats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value czarny_hp_now range czarny_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if czarny_hp_now/czarny_hp > 0.5 else
                        "#ffcc00" if czarny_hp_now/czarny_hp > 0.2 else
                        "#ff0000"
                    )

                text "[czarny_hp_now]/[czarny_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [czarny_min_attack_now]-[czarny_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen braun_stats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value braun_hp_now range braun_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if braun_hp_now/braun_hp > 0.5 else
                        "#ffcc00" if braun_hp_now/braun_hp > 0.2 else
                        "#ff0000"
                    )

                text "[braun_hp_now]/[braun_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [braun_min_attack_now]-[braun_max_attack_now]" style "dmg_text" size 20 xalign 0.5






screen luszcz1_stats():
    fixed:
        xpos 0.24
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value luszcz_hp_now range luszcz_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if luszcz_hp_now/luszcz_hp > 0.5 else
                        "#ffcc00" if luszcz_hp_now/luszcz_hp > 0.2 else
                        "#ff0000"
                    )

                text "[luszcz_hp_now]/[luszcz_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value luszcz_sp_now range luszcz_sp xsize 240 ysize 20:
                    left_bar Solid("#ff69b4")

                text "[luszcz_sp_now]/[luszcz_sp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [luszcz_min_attack_now]-[luszcz_max_attack_now]" style "dmg_text" size 20 xalign 0.5

screen eminem1_stats():
    fixed:
        xpos 0.24
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value eminem_hp_now range eminem_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if eminem_hp_now/eminem_hp > 0.5 else
                        "#ffcc00" if eminem_hp_now/eminem_hp > 0.2 else
                        "#ff0000"
                    )

                text "[eminem_hp_now]/[eminem_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value eminem_sp_now range eminem_sp xsize 240 ysize 20:
                    left_bar Solid("#ff69b4")

                text "[eminem_sp_now]/[eminem_sp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [eminem_min_attack_now]-[eminem_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen urban1_stats():
    fixed:
        xpos 0.24
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value urban_hp_now range urban_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if urban_hp_now/urban_hp > 0.5 else
                        "#ffcc00" if urban_hp_now/urban_hp > 0.2 else
                        "#ff0000"
                    )

                text "[urban_hp_now]/[urban_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value urban_sp_now range urban_sp xsize 240 ysize 20:
                    left_bar Solid("#ff69b4")

                text "[urban_sp_now]/[urban_sp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [urban_min_attack_now]-[urban_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen zyd1_stats():
    fixed:
        xpos 0.24
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value zyd_hp_now range zyd_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if zyd_hp_now/zyd_hp > 0.5 else
                        "#ffcc00" if zyd_hp_now/zyd_hp > 0.2 else
                        "#ff0000"
                    )

                text "[zyd_hp_now]/[zyd_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value zyd_sp_now range zyd_sp xsize 240 ysize 20:
                    left_bar Solid("#ff69b4")

                text "[zyd_sp_now]/[zyd_sp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [zyd_min_attack_now]-[zyd_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen kazuma1_stats():
    fixed:
        xpos 0.24
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value kazuma_hp_now range kazuma_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if kazuma_hp_now/kazuma_hp > 0.5 else
                        "#ffcc00" if kazuma_hp_now/kazuma_hp > 0.2 else
                        "#ff0000"
                    )

                text "[kazuma_hp_now]/[kazuma_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value kazuma_sp_now range kazuma_sp xsize 240 ysize 20:
                    left_bar Solid("#ff69b4")

                text "[kazuma_sp_now]/[kazuma_sp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [kazuma_min_attack_now]-[kazuma_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen tarczownik1_stats():
    fixed:
        xpos 0.24
        ypos 0.44
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value tarczownik_hp_now range tarczownik_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if tarczownik_hp_now/tarczownik_hp > 0.5 else
                        "#ffcc00" if tarczownik_hp_now/tarczownik_hp > 0.2 else
                        "#ff0000"
                    )

                text "[tarczownik_hp_now]/[tarczownik_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value tarczownik_sp_now range tarczownik_sp xsize 240 ysize 20:
                    left_bar Solid("#ff69b4")

                text "[tarczownik_sp_now]/[tarczownik_sp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [tarczownik_min_attack_now]-[tarczownik_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen luszcz2_stats():
    fixed:
        xpos 0.24
        ypos 0.93
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value luszcz_hp_now range luszcz_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if luszcz_hp_now/luszcz_hp > 0.5 else
                        "#ffcc00" if luszcz_hp_now/luszcz_hp > 0.2 else
                        "#ff0000"
                    )

                text "[luszcz_hp_now]/[luszcz_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value luszcz_sp_now range luszcz_sp xsize 240 ysize 20:
                    left_bar Solid("#ff69b4")

                text "[luszcz_sp_now]/[luszcz_sp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [luszcz_min_attack_now]-[luszcz_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen eminem2_stats():
    fixed:
        xpos 0.24
        ypos 0.93
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value eminem_hp_now range eminem_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if eminem_hp_now/eminem_hp > 0.5 else
                        "#ffcc00" if eminem_hp_now/eminem_hp > 0.2 else
                        "#ff0000"
                    )

                text "[eminem_hp_now]/[eminem_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value eminem_sp_now range eminem_sp xsize 240 ysize 20:
                    left_bar Solid("#ff69b4")

                text "[eminem_sp_now]/[eminem_sp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [eminem_min_attack_now]-[eminem_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen urban2_stats():
    fixed:
        xpos 0.24
        ypos 0.93
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value urban_hp_now range urban_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if urban_hp_now/urban_hp > 0.5 else
                        "#ffcc00" if urban_hp_now/urban_hp > 0.2 else
                        "#ff0000"
                    )

                text "[urban_hp_now]/[urban_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value urban_sp_now range urban_sp xsize 240 ysize 20:
                    left_bar Solid("#ff69b4")

                text "[urban_sp_now]/[urban_sp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [urban_min_attack_now]-[urban_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen zyd2_stats():
    fixed:
        xpos 0.24
        ypos 0.93
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value zyd_hp_now range zyd_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if zyd_hp_now/zyd_hp > 0.5 else
                        "#ffcc00" if zyd_hp_now/zyd_hp > 0.2 else
                        "#ff0000"
                    )

                text "[zyd_hp_now]/[zyd_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value zyd_sp_now range zyd_sp xsize 240 ysize 20:
                    left_bar Solid("#ff69b4")

                text "[zyd_sp_now]/[zyd_sp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [zyd_min_attack_now]-[zyd_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen kazuma2_stats():
    fixed:
        xpos 0.24
        ypos 0.93
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value kazuma_hp_now range kazuma_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if kazuma_hp_now/kazuma_hp > 0.5 else
                        "#ffcc00" if kazuma_hp_now/kazuma_hp > 0.2 else
                        "#ff0000"
                    )

                text "[kazuma_hp_now]/[kazuma_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value kazuma_sp_now range kazuma_sp xsize 240 ysize 20:
                    left_bar Solid("#ff69b4")

                text "[kazuma_sp_now]/[kazuma_sp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [kazuma_min_attack_now]-[kazuma_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen tarczownik2_stats():
    fixed:
        xpos 0.24
        ypos 0.93
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value tarczownik_hp_now range tarczownik_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if tarczownik_hp_now/tarczownik_hp > 0.5 else
                        "#ffcc00" if tarczownik_hp_now/tarczownik_hp > 0.2 else
                        "#ff0000"
                    )

                text "[tarczownik_hp_now]/[tarczownik_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value tarczownik_sp_now range tarczownik_sp xsize 240 ysize 20:
                    left_bar Solid("#ff69b4")

                text "[tarczownik_sp_now]/[tarczownik_sp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [tarczownik_min_attack_now]-[tarczownik_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen luszcz3_stats():
    fixed:
        xpos 0.11
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value luszcz_hp_now range luszcz_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if luszcz_hp_now/luszcz_hp > 0.5 else
                        "#ffcc00" if luszcz_hp_now/luszcz_hp > 0.2 else
                        "#ff0000"
                    )

                text "[luszcz_hp_now]/[luszcz_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value luszcz_sp_now range luszcz_sp xsize 240 ysize 20:
                    left_bar Solid("#ff69b4")

                text "[luszcz_sp_now]/[luszcz_sp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [luszcz_min_attack_now]-[luszcz_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen eminem3_stats():
    fixed:
        xpos 0.11
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value eminem_hp_now range eminem_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if eminem_hp_now/eminem_hp > 0.5 else
                        "#ffcc00" if eminem_hp_now/eminem_hp > 0.2 else
                        "#ff0000"
                    )

                text "[eminem_hp_now]/[eminem_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value eminem_sp_now range eminem_sp xsize 240 ysize 20:
                    left_bar Solid("#ff69b4")

                text "[eminem_sp_now]/[eminem_sp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [eminem_min_attack_now]-[eminem_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen urban3_stats():
    fixed:
        xpos 0.11
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value urban_hp_now range urban_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if urban_hp_now/urban_hp > 0.5 else
                        "#ffcc00" if urban_hp_now/urban_hp > 0.2 else
                        "#ff0000"
                    )

                text "[urban_hp_now]/[urban_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value urban_sp_now range urban_sp xsize 240 ysize 20:
                    left_bar Solid("#ff69b4")

                text "[urban_sp_now]/[urban_sp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [urban_min_attack_now]-[urban_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen zyd3_stats():
    fixed:
        xpos 0.11
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value zyd_hp_now range zyd_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if zyd_hp_now/zyd_hp > 0.5 else
                        "#ffcc00" if zyd_hp_now/zyd_hp > 0.2 else
                        "#ff0000"
                    )

                text "[zyd_hp_now]/[zyd_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value zyd_sp_now range zyd_sp xsize 240 ysize 20:
                    left_bar Solid("#ff69b4")

                text "[zyd_sp_now]/[zyd_sp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [zyd_min_attack_now]-[zyd_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen kazuma3_stats():
    fixed:
        xpos 0.11
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value kazuma_hp_now range kazuma_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if kazuma_hp_now/kazuma_hp > 0.5 else
                        "#ffcc00" if kazuma_hp_now/kazuma_hp > 0.2 else
                        "#ff0000"
                    )

                text "[kazuma_hp_now]/[kazuma_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value kazuma_sp_now range kazuma_sp xsize 240 ysize 20:
                    left_bar Solid("#ff69b4")

                text "[kazuma_sp_now]/[kazuma_sp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [kazuma_min_attack_now]-[kazuma_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen tarczownik3_stats():
    fixed:
        xpos 0.11
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value tarczownik_hp_now range tarczownik_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if tarczownik_hp_now/tarczownik_hp > 0.5 else
                        "#ffcc00" if tarczownik_hp_now/tarczownik_hp > 0.2 else
                        "#ff0000"
                    )

                text "[tarczownik_hp_now]/[tarczownik_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value tarczownik_sp_now range tarczownik_sp xsize 240 ysize 20:
                    left_bar Solid("#ff69b4")

                text "[tarczownik_sp_now]/[tarczownik_sp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            text "ATK: [tarczownik_min_attack_now]-[tarczownik_max_attack_now]" style "dmg_text" size 20 xalign 0.5


screen luszcz3_speedstats():
    fixed:
        xpos 0.11
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value luszcz_mana range 10 xsize 240 ysize 20:
                    left_bar Solid("#4e077e")

                text "[luszcz_mana]/10" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5
                
            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value luszcz_hp_now range luszcz_hp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if luszcz_hp_now/luszcz_hp > 0.5 else
                        "#ffcc00" if luszcz_hp_now/luszcz_hp > 0.2 else
                        "#ff0000"
                    )

                text "[luszcz_hp_now]/[luszcz_hp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

screen akane_speedstats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value akane_mana range 10 xsize 240 ysize 20:
                    left_bar Solid("#4e077e")

                text "[akane_mana]/10" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value akane_shp_now range akane_shp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if akane_shp_now/akane_shp > 0.5 else
                        "#ffcc00" if akane_shp_now/akane_shp > 0.2 else
                        "#ff0000"
                    )

                text "[akane_shp_now]/[akane_shp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5
                
screen ram_speedstats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value ram_mana range 10 xsize 240 ysize 20:
                    left_bar Solid("#4e077e")

                text "[ram_mana]/10" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value ram_shp_now range ram_shp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if ram_shp_now/ram_shp > 0.5 else
                        "#ffcc00" if ram_shp_now/ram_shp > 0.2 else
                        "#ff0000"
                    )

                text "[ram_shp_now]/[ram_shp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

screen rem_speedstats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value rem_mana range 10 xsize 240 ysize 20:
                    left_bar Solid("#4e077e")

                text "[rem_mana]/10" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value rem_shp_now range rem_shp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if rem_shp_now/rem_shp > 0.5 else
                        "#ffcc00" if rem_shp_now/rem_shp > 0.2 else
                        "#ff0000"
                    )

                text "[rem_shp_now]/[rem_shp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

screen faris_speedstats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value faris_mana range 10 xsize 240 ysize 20:
                    left_bar Solid("#4e077e")

                text "[faris_mana]/10" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value faris_shp_now range faris_shp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if faris_shp_now/faris_shp > 0.5 else
                        "#ffcc00" if faris_shp_now/faris_shp > 0.2 else
                        "#ff0000"
                    )

                text "[faris_shp_now]/[faris_shp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

screen tanya_speedstats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value tanya_mana range 10 xsize 240 ysize 20:
                    left_bar Solid("#4e077e")

                text "[tanya_mana]/10" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value tanya_shp_now range tanya_shp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if tanya_shp_now/tanya_shp > 0.5 else
                        "#ffcc00" if tanya_shp_now/tanya_shp > 0.2 else
                        "#ff0000"
                    )

                text "[tanya_shp_now]/[tanya_shp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

screen ola_speedstats():
    fixed:
        xpos 0.89
        ypos 0.695
        xanchor 0.5

        vbox:
            spacing 6
            xalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value ola_mana range 10 xsize 240 ysize 20:
                    left_bar Solid("#4e077e")

                text "[ola_mana]/10" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5

            fixed:
                xalign 0.5
                xsize 240
                ysize 20

                bar value ola_shp_now range ola_shp xsize 240 ysize 20:
                    left_bar Solid(
                        "#00cc00" if ola_shp_now/ola_shp > 0.5 else
                        "#ffcc00" if ola_shp_now/ola_shp > 0.2 else
                        "#ff0000"
                    )

                text "[ola_shp_now]/[ola_shp]" size 16 color "#ffffff" outlines [(1, "#00000080", 0, 0)] xalign 0.5 yalign 0.5








screen luszcz_karty_screen():

    zorder 100

    frame:
        xalign 0.5
        yalign 1.0
        yoffset -15
        background "#0009"
        padding (12, 12)

        hbox:
            spacing 12

            # Twardy jak Skała
            if luszcz_skala == 1:
                add Transform(
                    "images/cards/skala.png",
                    xysize=(270, 360),
                    alpha=0.4 if luszcz_mana < 4 else 1.0
                )

            # Ręce, które leczą
            if luszcz_rece == 1:
                add Transform(
                    "images/cards/rece.png",
                    xysize=(270, 360),
                    alpha=0.4 if luszcz_mana < 8 else 1.0
                )

            # Steeeeal
            if luszcz_steeeeal == 1:
                add Transform(
                    "images/cards/steeeeal.png",
                    xysize=(270, 360),
                    alpha=0.4 if luszcz_mana < 3 else 1.0
                )

            # Drill, baby, drill
            if luszcz_drill == 1:
                add Transform(
                    "images/cards/drill.png",
                    xysize=(270, 360),
                    alpha=0.4 if luszcz_mana < 10 else 1.0
                )

            # Atak wymierzony w stopy
            if luszcz_stopy == 1:
                add Transform(
                    "images/cards/stopy.png",
                    xysize=(270, 360),
                    alpha=0.4 if luszcz_mana < 1 else 1.0
                )

            # Atak wymierzony w kolano
            if luszcz_kolano == 1:
                add Transform(
                    "images/cards/kolano.png",
                    xysize=(270, 360),
                    alpha=0.4 if luszcz_mana < 3 else 1.0
                )

            # Atak wymierzony w brzuch
            if luszcz_brzuch == 1:
                add Transform(
                    "images/cards/brzuch.png",
                    xysize=(270, 360),
                    alpha=0.4 if luszcz_mana < 5 else 1.0
                )

            # Atak wymierzony w potylicę
            if luszcz_potylice == 1:
                add Transform(
                    "images/cards/potylice.png",
                    xysize=(270, 360),
                    alpha=0.4 if luszcz_mana < 7 else 1.0
                )