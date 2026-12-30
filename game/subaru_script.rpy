default sallozaur = 0
default luszcz_ble = 0

transform przejazd:
    yalign 1.0
    xoffset -1200
    linear 3.0 xoffset 1920

label subaru:
    label subaru1:
        play sound "audio/sfx/traveling.mp3" 
        $ rynek = 0
        $ sloneczna = 0
        $ alejka = 0
        $ parking = 1
        $ wolbromska = 0
        $ bohaterow_wrzesnia = 0
        $ lipowa = 0
        $ granica = 0
        if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
            scene bg black with fade
            scene bg parking with fade
        else:
            scene bg black with fade
            scene bg parking_noc with fade

        show subaru neutral at slightleft
        show luszcz neutral right at slightright

        subaru "Ej czekaj!"

        luszcz "..?"

        subaru "To ty byłeś tym gościem co skoczył sobie ze skałki!?"

        luszcz "Eeee, nawet jeśli to co Cię to interesuje"

        subaru "całkiem jak ja w młodości..."

        luszcz "..?"

        subaru "Wiesz co? Mam do Ciebie prośbę!"
        subaru "Bo widzisz, zostałem zaproszony na osiemnastkę mojego przyjaciela"
        subaru "Tylko, że on mieszka w tym obrzydliwym Krakowie i troche boję się, że ktoś mnie pobije"
        subaru "Poszedłbyś ze mną na te urodziny?"

        menu:
            "{b}spoko{/b}":
                luszcz "Emmm spoko"

                subaru "Zapłace Ci jeśli chcesz, albo zrobie coś innego, albo..."
                subaru "O to sigma, to eeee to ja będe czekał na placu budowy tylko przyjdź z rana, bo się nie wyrobimy!"

                luszcz "(Poczułem wdzięczność bijącą od Subaru...)"

                play music "audio/music/mope.mp3"
                scene bg interrogation_room with pushup
                show luszcz prison at slightright
                show bartuch neutral at slightleft
                bartuch "Byłem zdumiony tym, że wszystko ci się zawsze udawało"
                bartuch "Musiałeś jakoś zwiększyć swoje szanse na sukces..."
                bartuch "Kto ci w tym pomógł!?"
                
                if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                    scene bg parking with Fade(1.0, 0.5, 1.0, color="#fff")
                else:
                    scene bg parking_noc with Fade(1.0, 0.5, 1.0, color="#fff")
                show luszcz neutral at center

                $ renpy.pause(0.5)

                $ social_links["subaru"]["known"] = True
                
                $ renpy.music.set_volume(0.25, delay=0.3)
                show social_credits zorder 15 with dissolve
                play sound "audio/sfx/tarot.mp3"
                $ renpy.pause(14.0)
                hide social_credits with dissolve
                $ renpy.music.set_volume(1.0, delay=0.3)
                
                if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                    play music "audio/music/pole.mp3"
                else:
                    play music "audio/music/pole_noc.mp3"

                stop sound

                subaru "To do zobaczenia!"

                hide subaru
                luszcz "..."
                luszcz "anyway"

            "{b}nie{/b}":
                luszcz "Sory, ale nie..."

                play sound "audio/sfx/rbd2.mp3"

                $ renpy.pause(0.7)

                voice "audio/voice/subaru1.mp3"
                show subaru krzyk

                subaru "Aaaaaaaaaaaaaaaaaaaaaaaaagggggghhhhhhhhh!"

                show subaru krzyk2

                subaru "dobra, jak nie chcesz to nie!"

                hide subaru

                luszcz "..."
                luszcz "dziwak"
        
        hide luszcz
        jump parking2
    
    label subaru2:
        scene bg plac with fade
        play music "audio/music/dinozaur.mp3"
        show luszcz neutral at slightleft
        show subaru neutral right at slightright

        subaru "O jesteś, cóż za wspaniały widok!"
        subaru "Myślałem, że już nie przyjdziesz Łuszczu!"

        luszcz "Skąd wiesz jak się nazywam?"

        subaru "Ohhh, cóż za słonneczny dzień się nam dziś trafił!"
        subaru "Mam nadzieję, że nasza podróż przebiegnie bezproblemowo!"

        luszcz "..."

        subaru "Chodźmy już do Patrasche zanim się na nas zdenerwuje!"

        luszcz "Kim jest Patrasche?"

        subaru "Zobaczysz za chwile, jest niedaleko"

        luszcz "..."
        luszcz "no dobra"

        scene bg poludnie2 with fade
        play music "audio/music/dinozaur.mp3"
        show luszcz neutral at left
        show subaru neutral zorder 5 at slightleft

        subaru "Cześć Patrasche! Wszystko wporządku?"

        $ allozaur.name = "Patrasche"

        allozaur "Raaawr"

        if allozaur_social_link == 0:
            $ sallozaur = 1
            $ allozaur_social_link = 1
            luszcz "Mamy w Skale aullozaura!!!"

            subaru "Tak! I do tego tak wspaniałego!"
            subaru "Prawda Patrasche?"

            allozaur "Raaawr, Raaawr!"

            subaru "Możesz tu przychodzić od czasu do czasu go nakarmić"
            subaru "Jest lekko wybredny, ale dobrym dinożarłem nie pogardzi!"

            luszcz "Napewno tak zrobię!"

        else:
            luszcz "Nazywasz się Patrasche?"

            allozaur "Raaawr, Raaawr!"

            subaru "O czyli wy się już znacie?"

            luszcz "Kiedyś się zdarzyło"

            subaru "To wspaniale, znakomicie!"
        
        subaru "Dobra, dobra ale wracając do tematu"
        subaru "Może się już domyśliłeś, ale nie spotkaliśmy się z Patrasche bez powodu!"
        subaru "Gdyż to Patrasche zawiezie nas na osiemnastkę!"

        luszcz "BĘDZIEMY JECHAĆ NA AULLOZAURZE!!!"

        allozaur "Raaawr, Raaawr!"

        subaru "Oho, chyba Patrasche cię polubił"

        show luszcz blush

        luszcz "..."

        subaru "Dobraaaaa! Czas wyruszyć w tą wspaniałą przygodę!"

        stop music
        scene bg black with fade
        
        show patrasche neutral right at przejazd

        "{i}*2 godziny później*{/i}"

        scene bg zielonki with fade
        play music "audio/music/natura.mp3"

        show patrasche neutral right at left 

        subaru "Ohhhh, zbliżamy się do Krakowa!"
        subaru "W sumie możemy tu zrobić sobie przerwę, bo za Zielonkami zaczyna się już Kraków"

        show patrasche neutral2 right

        show subaru neutral zorder 7 at left
        show luszcz neutral zorder 7 at slightleft

        luszcz "Aaaagghhhh, moje poślady..."

        subaru "Hahaha! Widzę, że podróż dała ci się we znaki!"

        show luszcz neutral right zorder 7 at center

        luszcz "Dwie godziny na grzbiecie dinozaura. Nie wiem, czego się spodziewałę"

        subaru "Ależ nie ma powodu do narzekania! Spójrz w jak wspaniałe miejsce dotarliśmy!"

        luszcz "To są Zielonki..."
        luszcz "Chwila Zielonki..?"
        luszcz "..."
        luszcz "Jesteś głodny?"

        subaru "Masakrycznie!"

        luszcz "To dobrze się składa, bo jest tu dobry Kebab w którym mój kolega miał swój pierwszy raz!"

        subaru "Hahaha! W takim razie sprawdźmy czy jest równie dobry, jak mówisz!"

        play music "audio/music/kebab.mp3"
        scene bg kebab2 with fade 
        show luszcz neutral right at center
        show subaru neutral right at right

        luszcz "Dzień dobry"
        luszcz "Chciałbym zamówić kebaba…"

        menu:
            "{b}Jakiego kebaba chcę..?{/b}"

            "{b}Zwykły{/b}":
                $ ado += 1

                menu:
                    "{b}Jakie mięso chcę..?{/b}"

                    "{b}Baraninę{/b}":
                        luszcz "Baraninę"

                    "{b}Wołowinę{/b}":
                        luszcz "Wołowinę"

                    "{b}Kurczaka{/b}":
                        luszcz "Kurczaka"
                    
                    "{b}Miszany{/b}":
                        luszcz "Mięso miszane"

                menu:
                    "{b}Jaki sos chcę..?{/b}"

                    "{b}Sos ostry{/b}":
                        $ os = 1
                        luszcz "Sos ostry"

                    "{b}Sos łagodny{/b}":
                        $ lag = 1
                        luszcz "Sos łagodny"

            "{b}Samo mięso{/b}":
                luszcz "Z samym mięsem..."

                turek2 "Nie mamy z samym mięsem!"

                luszcz "Jak to nie macie z samym mięsem!?"

                turek2 "Nie umiem go zrobić to nie mamy"
                turek2 "Mogę panu co najwyżej zwyczajnego zaoferować!"

                menu:
                    "{b}Zgódź się{/b}":
                        luszcz "Pana brat, by umiał zrobić z samym mięsem!"
                        luszcz "Ale dobra, niech już będzie"
                        luszcz "W takim razie węzmę..."

                        menu:
                            "{b}Jakie mięso chcę..?{/b}"

                            "{b}Baraninę{/b}":
                                luszcz "Baraninę"

                            "{b}Wołowinę{/b}":
                                luszcz "Wołowinę"

                            "{b}Kurczaka{/b}":
                                luszcz "Kurczaka"
                            
                            "{b}Miszany{/b}":
                                luszcz "Mięso miszane"

                        menu:
                            "{b}Jaki sos chcę..?{/b}"

                            "{b}Sos ostry{/b}":
                                $ os = 1
                                luszcz "Sos ostry"

                            "{b}Sos łagodny{/b}":
                                $ lag = 1
                                luszcz "Sos łagodny"


                    "{b}Powiedz, że nie chcesz!{/b}":
                        luszcz "Jak nie ma z samym mięsem to ja tego gówna nie jem!"

                        $ luszcz_ble = 1

                        show luszcz neutral right at right
                        show subaru neutral right at center

                        subaru "Ale ja zjem..."
                        subaru "Poproszę miszany i sos..."

                        play sound "audio/sfx/rbd2.mp3"

                        $ renpy.pause(0.7)

                        subaru "...łagodny"

                        turek2 "Robi się szefie 😊"

                        turek2 "turturtur tur"
                        turek2 "tur tur tur tur tur"
                        turek2 "tur turtur"

            "{b}Bez mięsa{/b}":
                luszcz "Bez mięsa..."

                menu:
                    "{b}Jaki sos chcę..?{/b}"

                    "{b}Sos ostry{/b}":
                        $ os = 1
                        luszcz "Sos ostry"

                    "{b}Sos łagodny{/b}":
                        $ lag = 1
                        luszcz "Sos łagodny"
        
        turek "Robi się szefie 😊"

        turek "turturtur tur"
        turek "tur tur tur tur tur"
        turek "tur turtur"

        show janiak neutral at right

        if luszcz_ble == 1:
            show luszcz neutral right at center
            show subaru neutral right at slightleft
        else:
            show luszcz neutral right at slightleft
            show subaru neutral right at center

        janiak "Dzień dobry, poproszę kebaba..."
        janiak "KIM SĄ CI LUDZIE!?"

        if luszcz_ble == 1:
            show luszcz neutral at center
            show subaru neutral at slightleft
        else:
            show luszcz neutral at slightleft
            show subaru neutral at center
        
        luszcz "Eeeee, my tu tylko kebaba kupujemy..."

        janiak "Nie pytam co robicie tylko kim jesteście!"
        janiak "My w gminie zielonki nie lubimy obcych!"

        luszcz "Ale, ale my tu tylko na chwile, przejazdem..."

        janiak "Posłowie z Krakowa też tak mówili!"
        janiak "Po czym nas zaatakowali!"

        luszcz "Kraków też was próbuje zniszczyć!?"

        janiak "Nie próbuj mi mamić oczu!"
        janiak "Po tym zdradzieckim ataku zamkneliśmy wszystkie drogi do gminy zielonki i odizolowaliśmy się od zewnętrznego świata!"
        janiak "Więc skoro was nie znam i się tu dostaliście to znaczy, że jesteście krakowskimi szpiegami!"

        luszcz "Nie, nie to nie tak!"
        luszcz "My jesteśmy ze Skały i również nie lubimy Krakowa!"
        luszcz "Ja jestem nawet przywódcą ruchu, który ma powstrzymać włączenie krakowa do Skały"

        janiak "To jak niby tu się dostaliście jak nie ma dróg!?"

        luszcz "Przyjechaliśmy na dinozaurze przez las więc nie było problemu"

        janiak "A dobra to okej"
        janiak "A gdzie jedziecie?"

        luszcz "Na osiemnastkę Daniela"

        janiak "Kim jest Daniel?"

        luszcz "HAPPY BIRTHDAY DANIEL!"

        janiak "Kim jest Daniel?"

        luszcz "HAPPY BIRTHDAY DANIEL!"

        janiak "Kim jest Daniel?"

        luszcz "HAPPY BIRTHDAY DANIEL!"

        janiak "Kim jest Daniel?"

        luszcz "HAPPY BIRTHDAY DANIEL!"

        janiak "Kim jest Daniel?"

        luszcz "HAPPY BIRTHDAY DANIEL!"

        janiak "A idź pan w chuj!"

        hide janiak

        luszcz "..."

        turek2 "Proszę gotowe!"

        if luszcz_ble == 1:
            show luszcz neutral right at center
            show subaru neutral right at slightleft

            turek2 "Smacznego!"

            subaru "Dziękuję panie bracie turka!"
            subaru "Serwus!"

        else:
            show luszcz neutral right at slightleft
            show subaru neutral right at center

            turek2 "Smacznego!"

            luszcz "Dziękuję panie bracie turka!"
            luszcz "Serwus!"
        
        scene bg zielonki with fade
        play music "audio/music/natura.mp3"
        
        show patrasche neutral2 right at left

        if luszcz_ble == 1:
            show luszcz neutral right zorder 7 at slightright
            show subaru neutral zorder 7 at slightleft

            subaru "A mniam mniam mniam, pychotka!"
            subaru "Mogłeś sobie wziąć!"

            luszcz "..."
            luszcz "Jedźmy dalej"

        else:
            show luszcz neutral zorder 7 at slightleft
            show subaru neutral right zorder 7 at slightright

            luszcz "A mniam mniam mniam, pychotka!"

            subaru "Nooo, ten kebab jest wypas!"

            luszcz "..."
            luszcz "Dobra to jedźmy dalej jak zjedzone!"

        stop music
        scene bg black with fade
        
        show patrasche neutral right at przejazd

        "{i}*Kilka kilometrów dalej*{/i}"

        scene bg zielonki with fade
        play music "audio/music/natura.mp3"


