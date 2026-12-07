default nie_mam = 0
default gole_rence = 0
default crac = 0

label kibole:
    label kibole1:
        scene bg czerwony with fade
        show luszcz neutral at center
        luszcz "puk puk"
        nikt "Kto tam?"
        luszcz "Dostawa krówek!"

        show piotrek neutral at slightright
        show luszcz neutral at slightleft

        $ krowka = 0

        piotrek "Oooo, dawaj mi to"
        piotrek "Krystian, słuchaj, krówki przyszły!"

        show piotrek neutral at right
        show luszcz neutral at left
        show krystian neutral at center

        krystian "Jezus wreszcie kocham to gówno"
        krystian "Dziękujemy bardzo oto zapłata"

        $ social_links["mleczarz"]["rank"] += 1
        
        if krowko_limit == 1:
            $ social_links["mleczarz"]["description"] = "Dostarczyłem dzisiejszą krówkę do klienta..."
            $ social_links["mleczarz"]["show_meeting"] = False
        
        else:
            $ social_links["mleczarz"]["description"] = "Mogę odebrać dzisiejszą krówkę od mleczarza..."
            $ social_links["mleczarz"]["location"] = "Mleczarnia"
            $ social_links["mleczarz"]["time"] = "08:00 - 18:00"

        $ mleczarz_social_link = 3
        $ money += 2
        "{i}*do ekwipunku zostały dodane 2 portfele*{/i}"

        luszcz "A dziękuję"

        piotrek "Ej a może napiwek damy"

        krystian "Jaki napiwek to nie jest restauracja"

        piotrek "Ale to jest usługa i on nam przynosi rzeczy"
        piotrek "Patrz jak chłop wygląda, ewidentnie jest w potrzebie"

        krystian "W tyłku mam problemy dostawców po to ziomkom płacą żeby mi robili dobrze!"
        krystian "A nie na odwrót!"

        luszcz "ekhem"

        piotrek "Ej, bracie, brzmisz teraz jak potężny red flag."

        krystian "Jakby rozłożyć na niej białe paski to by się wszystko zgadzało"
        krystian "A, właśnie"
        krystian "Kolego, pytanko"
        krystian "Wisła czy Cracovia?"

        piotrek "Cracovia czy Wisła?"

        label kibole_wybory:
            menu:
                "{b}Wisła{/b}":
                    luszcz "Wisła"

                    krystian "Aahhhh tak jest!!"
                    krystian "30 - 29 cieniasie!"

                    piotrek "Dobra nie napawaj się tak"
                    piotrek "Oczywiście że nikt tu nie lubi Cracovi, jeśli nie lubi krakowa"

                    krystian "Sami se wybraliście taką lame-ass nazwę, Wisełka sobie pływa po całej polsce!"

                    piotrek "Dobra nieważne, fajnie, jak chcesz."

                    krystian "Nie no, pamiętasz zakład"
                    krystian "Pierwszy do 30 zbiera cały dom!"

                    piotrek "Nie no bez przesady"

                    krystian "Z!"
                    krystian "Jesteś moim niewolnikiem, albo lądujesz pod mostem!"

                    piotrek "…"
                    piotrek "Wybieram niewolę."

                    krystian "Bardzo dobrze. To co, może ogarnij kuchnię?"
                    krystian "A potem wyprasuj ubrania."
                    krystian "Jak zdążysz to będziesz mógł obejrzeć ze mną mecz masując moje stopy."

                    piotrek "Dobra, ale on nie musi tego słyszeć"

                    krystian "To ja tu decyduję czy musi czy nie."
                    krystian "Do Widzenia, niezmiernie dziękuję."

                    luszcz "(Poczułem wdzięczność wylewająca się od Krystiana...)"

                    play music "audio/music/mope.mp3"
                    scene bg interrogation_room with wipeup
                    show luszcz prison at slightright
                    show bartuch neutral at slightleft
                    bartuch "Byłem zdumiony, siatką wpłwów wśród honorowych miłośników walk huligańskich..."
                    bartuch "Ktoś musiał cię wprowadzić w to środowisko..."
                    bartuch "Kto to był!?"

                    scene bg czerwony with Fade(1.0, 0.5, 1.0, color="#fff")
                    show piotrek neutral at right
                    show luszcz neutral at left
                    show krystian neutral at center

                    $ renpy.pause(0.5)

                    $ social_links["krystian"]["known"] = True
                    $ social_links["krystian"]["description"] = "Kocham Wisłę!"
                    $ social_links["krystian"]["background_color"] = "#0a9120"
                    $ social_links["piotrek"]["known"] = True
                    $ social_links["piotrek"]["description"] = "Sorry ziomuś..."
                    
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

                    luszcz "Do widzenia"

                    hide krystian
                    hide piotrek

                    luszcz "Ah te kluby."

                    $ krystian_wybory = 2
                    $ piotrek_wybory = 10

                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        play music "audio/music/pole.mp3"
                    else:
                        play music "audio/music/pole_noc.mp3"
                    jump bohaterow_wrzesnia 
                
                "{b}Cracovia{/b}":
                    $ crac = 1
                    luszcz "Cracovia"

                    piotrek "Tak jest!!!"
                    piotrek "Jak ja się martwiłem…"
                    piotrek "30 do 29, wygrałem zakład!"
                    piotrek "Cracovia zawsze wygrywa!"

                    luszcz "(Poczułem dumę wylewająca się od Piotrka...)"

                    play music "audio/music/mope.mp3"
                    scene bg interrogation_room with wipeup
                    show luszcz prison at slightright
                    show bartuch neutral at slightleft
                    bartuch "Byłem zdumiony, siatką wpłwów wśród honorowych miłośników walk huligańskich..."
                    bartuch "Ktoś musiał cię wprowadzić w to środowisko..."
                    bartuch "Kto to był!?"

                    scene bg czerwony with Fade(1.0, 0.5, 1.0, color="#fff")
                    show piotrek neutral at right
                    show luszcz neutral at left
                    show krystian neutral at center

                    $ renpy.pause(0.5)

                    $ social_links["piotrek"]["known"] = True
                    $ social_links["piotrek"]["description"] = "Kocham Cracovie!"
                    $ social_links["piotrek"]["background_color"] = "#0a9120"
                    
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

                    krystian "Pierdole…"
                    krystian "Z tą całą ekspansją to oczywiście, że wszystko wygrywa!"
                    krystian "Przecież za niedługo i Skałe pochłonie!"
                    krystian "Wszystko schodzi na psy…"

                    piotrek "Ja tam się cieszę. Może klub na tym zyska. Nazwy mają znaczenie."
                    piotrek "Ale pozwól że będę bezpośredni."
                    piotrek "Zgodnie z założeniami zakładu, to już nie jest twój dom"

                    krystian "Ale mogę z tobą mieszkać?"

                    piotrek "Nie. potrzebuję miejsca i warunków na wynajem"
                    piotrek "Nie wiem jak odnajdę się finansowo gdy Kraków zajmie się tą okolicą więc od teraz można wynająć sobie ze mną mieszkanie."

                    krystian "Halo a ja co?? Ulica?!"

                    piotrek "Tak kończą przegrani."
                    piotrek "Plus, w po dziurki w nosie mam ciągłego słuchania o twoim obsranym klubie i zajmowaniem się tobą gdy wracasz z ustawek."
                    piotrek "Do widzenia!"

                    hide piotrek
                    show luszcz neutral at slightleft
                    show krystian neutral at slightright

                    krystian "…"

                    luszcz "Szczerze okropne z jego strony"

                    krystian "Ziomuś, to twoja wina."
                    krystian "Masz wpierdol"

                    play sound "audio/sfx/traveling.mp3" 
                    scene bg black with fade
                    scene bg krystian_fight with fade
                    play music "audio/music/natura.mp3"

                    show krystian neutral at slightright
                    show luszcz neutral at slightleft

                    krystian "Tutaj będzie dobrze"
                    krystian "Psy nie powinny przyjechać na czas"

                    luszcz "..?"

                    krystian "Dobra to ustalmy warunki walki..."
                    krystian "Z racji, iż jestem sam proponuje, aby było jeden na jeden honorowo"
                    krystian "Oczywiście, bez sprzętu bez niczego na gołe ręce"
                    krystian "Bo prawdziwi chuligani, to y bardziej ich to interesuje na ręce niż na jakieś noże to i to wszystko."
                    krystian "Pasują ci warunki?"

                    menu:
                        "{b}Tak{/b}":
                            $ gole_rence = 1
                            luszcz "W porządku, zawsze byłem fanem uczciwych i całkowicie bezpiecznych walk huligańskich"

                            krystian "no to dawaj"

                            $ spiknik = piknik
                            $ scake = cake
                            $ spills = pills
                            $ swoda = woda
                            $ sostry = ostry
                            $ slagodny = lagodny
                            $ sdrpepper = drpepper
                            $ sjabole = jabole
                            $ sroyal = royal
                            $ swarzywo = warzywo
                            $ sbanany = banany
                            $ sskalka = skalka
                            $ sgranat = granat
                            $ sluszcz_piguly = luszcz_piguly
                            $ seminem_piguly = eminem_piguly
                            $ surban_piguly = urban_piguly
                            $ szyd_piguly = zyd_piguly
                            $ skazuma_piguly = kazuma_piguly
                            $ sile_item = ile_item

                            jump fight121

                        "{b}Nie{/b}":
                            $ gole_rence = 2
                            luszcz "W dupie mam wasze gejowskie zasady, bez sprzetu nie ma zabawy i huj Cie obchodzi ile na ile sie klepiemy"

                            krystian "Taa? to spierdalaj"

                            $ spiknik = piknik
                            $ scake = cake
                            $ spills = pills
                            $ swoda = woda
                            $ sostry = ostry
                            $ slagodny = lagodny
                            $ sdrpepper = drpepper
                            $ sjabole = jabole
                            $ sroyal = royal
                            $ swarzywo = warzywo
                            $ sbanany = banany
                            $ sskalka = skalka
                            $ sgranat = granat
                            $ sluszcz_piguly = luszcz_piguly
                            $ seminem_piguly = eminem_piguly
                            $ surban_piguly = urban_piguly
                            $ szyd_piguly = zyd_piguly
                            $ skazuma_piguly = kazuma_piguly
                            $ sile_item = ile_item

                            jump fight121

                    label after_fight121:
                        if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                            scene bg krystian_fight with fade
                        else:
                            scene bg krystian_fight_noc with fade
                        show luszcz neutral at center

                        $ social_links["krystian"]["known"] = True
                        $ social_links["krystian"]["description"] = "Nienawidzę piłki nożnej."

                        if fight121_przegranko < 12:
                            $ teamlvl = teamlvl + 160 - 10*fight121_przegranko
                            if poziomlvl - teamlvl < 0:
                                $ teamlvl = teamlvl - poziomlvl
                                $ poziomlvl += 10
                                $ luszczlvl += 1
                                $ luszcz_hp += 1
                                $ luszcz_sp += 2
                                if eminem_sojusznik == 1:
                                    $ eminemlvl += 1
                                    $ eminem_hp += 1
                                    $ eminem_sp += 2
                                if zyd_sojusznik == 1:
                                    $ zydlvl += 1
                                    $ zyd_hp += 1
                                    $ zyd_sp += 2
                                if kazuma_sojusznik == 1:
                                    $ kazumalvl += 1
                                    $ kazuma_hp += 1
                                    $ kazuma_sp += 2
                                if urban_sojusznik == 1:
                                    $ urbanlvl += 1
                                    $ urban_hp += 1
                                    $ urban_sp += 2
                                if tarczownik_sojusznik == 1:
                                    $ tarczowniklvl += 1
                                    $ tarczownik_hp += 1
                                    $ tarczownik_sp += 2

                                if poziomlvl - teamlvl < 0:
                                    $ teamlvl = teamlvl - poziomlvl
                                    $ poziomlvl += 10
                                    $ luszczlvl += 1
                                    $ luszcz_hp += 1
                                    $ luszcz_sp += 2
                                    if eminem_sojusznik == 1:
                                        $ eminemlvl += 1
                                        $ eminem_hp += 1
                                        $ eminem_sp += 2
                                    if zyd_sojusznik == 1:
                                        $ zydlvl += 1
                                        $ zyd_hp += 1
                                        $ zyd_sp += 2
                                    if kazuma_sojusznik == 1:
                                        $ kazumalvl += 1
                                        $ kazuma_hp += 1
                                        $ kazuma_sp += 2
                                    if urban_sojusznik == 1:
                                        $ urbanlvl += 1
                                        $ urban_hp += 1
                                        $ urban_sp += 2
                                    if tarczownik_sojusznik == 1:
                                        $ tarczowniklvl += 1
                                        $ tarczownik_hp += 1
                                        $ tarczownik_sp += 2
                                
                                    if poziomlvl - teamlvl < 0:
                                        $ teamlvl = teamlvl - poziomlvl
                                        $ poziomlvl += 10
                                        $ luszczlvl += 1
                                        $ luszcz_hp += 1
                                        $ luszcz_sp += 2
                                        if eminem_sojusznik == 1:
                                            $ eminemlvl += 1
                                            $ eminem_hp += 1
                                            $ eminem_sp += 2
                                        if zyd_sojusznik == 1:
                                            $ zydlvl += 1
                                            $ zyd_hp += 1
                                            $ zyd_sp += 2
                                        if kazuma_sojusznik == 1:
                                            $ kazumalvl += 1
                                            $ kazuma_hp += 1
                                            $ kazuma_sp += 2
                                        if urban_sojusznik == 1:
                                            $ urbanlvl += 1
                                            $ urban_hp += 1
                                            $ urban_sp += 2
                                        if tarczownik_sojusznik == 1:
                                            $ tarczowniklvl += 1
                                            $ tarczownik_hp += 1
                                            $ tarczownik_sp += 2
                                        
                                        if poziomlvl - teamlvl < 0:
                                            $ teamlvl = teamlvl - poziomlvl
                                            $ poziomlvl += 10
                                            $ luszczlvl += 1
                                            $ luszcz_hp += 1
                                            $ luszcz_sp += 2
                                            if eminem_sojusznik == 1:
                                                $ eminemlvl += 1
                                                $ eminem_hp += 1
                                                $ eminem_sp += 2
                                            if zyd_sojusznik == 1:
                                                $ zydlvl += 1
                                                $ zyd_hp += 1
                                                $ zyd_sp += 2
                                            if kazuma_sojusznik == 1:
                                                $ kazumalvl += 1
                                                $ kazuma_hp += 1
                                                $ kazuma_sp += 2
                                            if urban_sojusznik == 1:
                                                $ urbanlvl += 1
                                                $ urban_hp += 1
                                                $ urban_sp += 2
                                            if tarczownik_sojusznik == 1:
                                                $ tarczowniklvl += 1
                                                $ tarczownik_hp += 1
                                                $ tarczownik_sp += 2
                                queue sound "audio/sfx/lewelek.mp3"
                                "{i}*Poziom twojej drużyny się podniósł!*{/i}"

                        $ fight121_przegranko = 0
                        luszcz "Nienawidzę piłki nożnej."
                        $ krystian_wybory = 10
                        $ piotrek_wybory = 2

                        if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                            play music "audio/music/pole.mp3"
                        else:
                            play music "audio/music/pole_noc.mp3"
                        jump bohaterow_wrzesnia 
                
                "{b}Piernik{/b}"if piernik == 1:
                    show luszcz piernik at slightleft
                    luszcz "Ej patrzcie jaki mam fajny piernik"

                    piotrek "…"
                    piotrek "Ej Krystian ten piernik jest dowalony"

                    krystian "Jak ty taki piernik zrobiłeś fajny"
                    krystian "Sztama chłopie za taki piernik chłopie…"

                    piotrek "Nic dodać nic ująć."
                    piotrek "A dasz gryza?"

                    luszcz "Nie"

                    piotrek "A to się pierdol"

                    krystian "Rel"

                    hide piotrek
                    show luszcz neutral at center
                    hide krystian 

                    $ social_links["krystian"]["known"] = True
                    $ social_links["piotrek"]["known"] = True

                    luszcz "Chryste, ale dodge."

                    $ krystian_wybory = 10
                    $ piotrek_wybory = 10

                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        play music "audio/music/pole.mp3"
                    else:
                        play music "audio/music/pole_noc.mp3"
                    jump bohaterow_wrzesnia 
                
                "{b}Biblia{/b}" if biblia == 1 and nie_mam == 0:
                    luszcz "Chłopaki, kochacie Boga?"

                    krystian "Tak"
                    
                    piotrek "Ja też"

                    luszcz "To morze poszukajmy odpowiedzi na wasze pytanie w biblii?"

                    "{i}Łuszcz wyjmuje biblie{/i}"

                    luszcz "Hm…"
                    luszcz "O! Tutaj!"
                    luszcz "“Dwa kluby powinny wziąć się w garść i zrobić sobie mecz o to który jest lepszy”,"

                    "{i}Łuszcz chowa biblie{/i}"

                    luszcz "powiedział jezus nazarejczykom."

                    krystian "Piotrek to jest w biblii."

                    piotrek "Noooo prawda.. Święta prawda.."

                    krystian "Ale jest problem, nie mamy piłki?"
                    krystian "Może weź.. Jak taki cwany jesteś to.."

                    piotrek "Daj nam jakąś piłkę to zagramy mecza."

                    krystian "Tak, dokładnie"

                    menu:
                        "{b}Nie mam{/b}":
                            luszcz "Nie mam piłki..."

                            krystian "To nie ma meczu!"

                            $ nie_mam = 1
                            jump kibole_wybory
                        
                        "{b}Zielona Kula{/b}" if zielona_kula == 1:
                            luszcz "Macie to coś."

                            $ zielona_kula = 0

                            krystian "Fuj chłopie to jest całe wilgotne"

                            piotrek "Ale wymiarami się zgadza. Niech będzie."
                            piotrek "Ciężkie czasy wymagają ciężkich ludzi."
                            piotrek "Dzięki, to co, widzimy się na boisku pod szkołą?"

                            krystian "W sumie racja, potrzebujemy świadka."

                            luszcz "(Poczułem nić porozumienia kiełkującą między mną a Krystianem i Piotrkiem...)"

                            play music "audio/music/mope.mp3"
                            scene bg interrogation_room with wipeup
                            show luszcz prison at slightright
                            show bartuch neutral at slightleft
                            bartuch "Byłem zdumiony, siatką wpłwów wśród honorowych miłośników walk huligańskich..."
                            bartuch "Ktoś musiał cię wprowadzić w to środowisko..."
                            bartuch "Kto to był!?"

                            scene bg czerwony with Fade(1.0, 0.5, 1.0, color="#fff")
                            show piotrek neutral at right
                            show luszcz neutral at left
                            show krystian neutral at center

                            $ renpy.pause(0.5)

                            $ social_links["piotrek"]["known"] = True
                            $ social_links["piotrek"]["max_rank"] = 2
                            $ social_links["piotrek"]["description"] = "Poprosił mnie, bym był światkiem jego pojedynku piłkarskiego z Krystianem..."
                            $ social_links["piotrek"]["background_color"] = "#151515"
                            $ social_links["piotrek"]["show_meeting"] = True
                            $ social_links["krystian"]["known"] = True
                            $ social_links["krystian"]["max_rank"] = 2
                            $ social_links["krystian"]["description"] = "Poprosił mnie, bym był światkiem jego pojedynku piłkarskiego z Piotrkiem..."
                            $ social_links["krystian"]["background_color"] = "#151515"
                            $ social_links["krystian"]["show_meeting"] = True
                            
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

                            luszcz "Może przyjdę, może nie."
                            luszcz "Czas pokaże."
                            luszcz "Żegnam was"

                            kip "Serwus"

                            $ kibole_social_link = 1
                            $ krystian_wybory = 1
                            $ piotrek_wybory = 1

                            if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                                play music "audio/music/pole.mp3"
                            else:
                                play music "audio/music/pole_noc.mp3"
                            jump bohaterow_wrzesnia 
                        
                        "{b}Głowa Nemeczka{/b}" if glowa == 1:
                            luszcz "Macie to coś."

                            $ glowa = 0
                            piotrek "Czy to nie jest czyjaś głowa?"
                            piotrek "Krystian dzwonimy na policję"

                            krystian "Piotrek czy coś ci się nie pomyliło?"
                            krystian "Śmierć konfidentom!"

                            luszcz "Śmierć konfidentą!"

                            piotrek "Śmierć konfidentom!"
                            piotrek "Racja, sory chłopaki"
                            piotrek "W miarę… działa jak piłka"

                            krystian "Ojoj, bo jeszcze przegrasz"
                            krystian "To co, widzimy się na boisku?"

                            piotrek "No tak, potrzebujemy świadka."

                            luszcz "(Poczułem nić porozumienia kiełkującą między mną a Krystianem i Piotrkiem...)"

                            play music "audio/music/mope.mp3"
                            scene bg interrogation_room with wipeup
                            show luszcz prison at slightright
                            show bartuch neutral at slightleft
                            bartuch "Byłem zdumiony, siatką wpłwów wśród honorowych miłośników walk huligańskich..."
                            bartuch "Ktoś musiał cię wprowadzić w to środowisko..."
                            bartuch "Kto to był!?"

                            scene bg czerwony with Fade(1.0, 0.5, 1.0, color="#fff")
                            show piotrek neutral at right
                            show luszcz neutral at left
                            show krystian neutral at center

                            $ renpy.pause(0.5)

                            $ social_links["piotrek"]["known"] = True
                            $ social_links["piotrek"]["max_rank"] = 2
                            $ social_links["piotrek"]["description"] = "Poprosił mnie, bym był światkiem jego pojedynku piłkarskiego z Krystianem..."
                            $ social_links["piotrek"]["background_color"] = "#151515"
                            $ social_links["piotrek"]["show_meeting"] = True
                            $ social_links["krystian"]["known"] = True
                            $ social_links["krystian"]["max_rank"] = 2
                            $ social_links["krystian"]["description"] = "Poprosił mnie, bym był światkiem jego pojedynku piłkarskiego z Piotrkiem..."
                            $ social_links["krystian"]["background_color"] = "#151515"
                            $ social_links["krystian"]["show_meeting"] = True
                            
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

                            luszcz "Może przyjdę, może nie."
                            luszcz "Czas pokaże."
                            luszcz "Żegnam was."

                            kip "Siema"

                            $ kibole_social_link = 1
                            $ krystian_wybory = 1
                            $ piotrek_wybory = 1

                            if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                                play music "audio/music/pole.mp3"
                            else:
                                play music "audio/music/pole_noc.mp3"
                            jump bohaterow_wrzesnia 

    label kibole2:
        scene bg boisko with fade
        show piotrek neutral at right
        show luszcz neutral at left
        show krystian neutral at center

        krystian "Dobrze że jesteś. Właśnie zaczynamy"

        piotrek "Zgadza się!"

        luszcz "Dobra, to ja tu usiądę i będę stąd oglądać"

        krystian "Okej"

        hide piotrek
        hide krystian
        show luszcz neutral at center

        krystian "Dobra, start!"

        "{i}Łuszcz zasypia{/i}"

        scene bg black with fade
        scene bg boisko with fade
        show piotrek neutral at right
        show krystian neutral at center
        piotrek "Ej, bracie, wstawaj!"
        show luszcz neutral at left

        krystian "Gra się już dawno skończyła a ty tak leżysz i chrapiesz."

        luszcz "Oh, em, haha, sory"
        luszcz "Piłka nożna jest taka kurde interesująca."
        luszcz "Jak mogłem."
        luszcz "To… kto wygrał?"

        piotrek "…"

        krystian "…"

        piotrek "Ej Krystian liczyłeś punkty?"

        krystian "Nie a ty?"

        piotrek "Deklu jak mogłeś zapomnieć…"
        piotrek "Znaczy ja też zapomniałem…"

        krystian "To co, gramy od nowa?"

        piotrek "Heh pewnie!"

        luszcz "Nie, czekajcie!"
        luszcz "Mam jurz werdykt"

        krystian "?"

        piotrek "?"

        luszcz "Bawiliście się tak dobże, że zapomnieliście po co gracie."
        luszcz "W mojej skromnej opinii, kluby ssają pałę"
        luszcz "Prawdziwa frajda w piłce, jest w piłce samej w sobie"
        luszcz "Wygrywa… miłość, panowie."
        luszcz "Miłość do gry."

        krystian "…"

        piotrek "…"

        krystian "Piotr, przelizałbym się z tobą gdybym był gejem"

        piotrek "Miałem powiedzieć dokładnie to samo!"

        luszcz "(Poczułem silną gejozę od Krystiana i Piotrka...)"
        $ social_links["krystian"]["rank"] = 2
        $ social_links["piotrek"]["rank"] = 2
        $ social_links["piotrek"]["background_color"] = "#0a9120"
        $ social_links["krystian"]["background_color"] = "#0a9120"
        $ social_links["piotrek"]["show_meeting"] = False
        $ social_links["krystian"]["show_meeting"] = False
        $ social_links["piotrek"]["description"] = "Łączy nas piłka!"
        $ social_links["krystian"]["description"] = "Łączy nas piłka!"
        show social_credits zorder 15 with dissolve
        $ renpy.pause(2.5)
        hide social_credits with dissolve

        krystian "To co, gramy jeszcze meczyk? For fun?"

        piotrek "Tak brachu, for fun."
        
        hide piotrek
        hide krystian
        show luszcz neutral at center

        luszcz "Ah… te piłkarzyki…"
        luszcz "Tak szybko dorastają…"
        luszcz "Dobże rze nie muszę jóż oglądać tych gierek."

        $ kibole_social_link = 2
        $ krystian_wybory = 2
        $ piotrek_wybory = 2

        if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
            play music "audio/music/pole.mp3"
        else:
            play music "audio/music/pole_noc.mp3"
        if rynek == 1:
            jump rynek
        if sloneczna == 1:
            jump sloneczna 
        if alejka == 1:
            jump alejka 
        if parking == 1:
            jump parking
        if wolbromska == 1:
            jump wolbromska
        if bohaterow_wrzesnia == 1:
            jump bohaterow_wrzesnia 
        if lipowa == 1:
            jump lipowa 
        if granica == 1:
            jump granica
