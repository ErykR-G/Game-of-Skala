default stol = 0
default eminem_gadka = 0
default kazuma_gadka = 0
default yusuke_gadka = 0
default zyd_gadka = 0
default urban_gadka = 0
default tarczownik_gadka = 0
default gadka = 0
default l1 = 0

default negocjacje_cena = 140000
default negocjacje_grzes = 3
default negocjacje_limit = 0

default tanya_znana = 0

default bomba = 1
default urban_spotkanie = 0
default alko_lvl = 0
default bralus = 0

default btask1 = 0
default btask2 = 0
default btask3 = 0
default btask4 = 0
default btask5 = 0
default btask6 = 0
default btask7 = 0
default btask8 = 0


default zapro = 0

default yusuke_dong = 0

default traktat = 0
default nein = 0
default negocjator = 0
default eksmisja = -1

define fastfade = Fade(0.35, 0.0, 0.35)

transform emerge_from_ground:
    xalign 1.0
    yalign 1.0
    yoffset 441

    linear 1.5 yoffset 0

default putinp = 0
default kalachp = 0
default maciakp = 0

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

default trump_lego = 0
default trump_papież = 0
default trump_jezus = 0
default trump_minecraft = 0

default koscik1 = 0
default koscik2 = 0
default koscik3 = 0

default ram_sf = 0
default rem_sf = 0
default faris_sf = 0
default tanya_sf = 0
default ola_sf = 0

default gerwazy1 = 0
default gerwazy2 = 0
default gerwazy3 = 0
default gerwazy4 = 0
default ola1 = 0
default angelina1 = 0
default angelina2 = 0
default angelina3 = 0
default angelina4 = 0

label bal:
    label bal1:
        $ zapro = 1
        hide screen secret_choice
        if gdzie_spisz == 0:
            show luszcz neutral at slightleft
            show tata neutral at slightright

            tata "Czego to synu nienawidzisz!?!?"

            luszcz "Eeee yyy eee"
            luszcz "Sorry tata, tak się wymskneło..."

            tata "No ja mam nadzieję!"
            tata "Ten kraj dał Ci wszystko co masz!!!"

            luszcz "Tak wiem tata..."

            tata "Noo, i żeby to się więcej nie powtórzyło!"

            luszcz "..."

            luszcz "A eee po coś przyszedłeś?"

            tata "A no tak"
            tata "Dostaliśmy zaproszenie na Bal u Ambasadora, który będzie dziś o 20:00 w naszej rodzimej Skale!"
            tata "Dlatego punkt 20:00 masz być już w domu gotowy do wyjścia!"

            luszcz "Ehhh, a muszę iść!?"

            tata "Musisz!"

            luszcz "dobrze tate"

            tata "O i byłbym zapomniał!"

            $ money += 3

            "{i}*3 Portfele zostały dodane do ekwipunku*{/i}"

            tata "Masz tu małe kieszonkowe i baw się dziś dobrze!"

            luszcz "Dzięki tate, tak zrobię"

            hide tata
            show luszcz neutral at center

            luszcz "(Ehhhh, no cóż chyba będzie trzeba udać się na ten głópi bal...)"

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
        
        else:
            show luszcz neutral at slightleft
            show tata neutral at slightright

            tata "Synu!??? Co ty tu robisz!?!?"

            luszcz "O cześć tata ja eeee..."

            tata "Wiesz jak się matka martwiła, że nie wróciłeś do domu!????"
            tata "Wydzwaniała chyba do drugiej w nocy, ale nie odbierałeś!!!!?!?!?!?"

            luszcz "Sorry tata, telefon mi się rozładował..."
            luszcz "To już się nie powtórzy."

            tata "No ja mam nadzieję!"

            luszcz "..."

            luszcz "A eee co tutaj robisz?"

            tata "Szukałem Ciebię, bo mam Ci coś do przekazania."
            tata "Dostaliśmy zaproszenie na Bal u Ambasadora, który będzie dziś o 20:00 w naszej rodzimej Skale!"
            tata "Dlatego punkt 20:00 masz być już w domu gotowy do wyjścia!"

            luszcz "Ehhh, a muszę iść!?"

            tata "Musisz!"

            luszcz "dobrze tate"

            tata "O i byłbym zapomniał!"

            $ money += 3

            "{i}*3 Portfele zostały dodane do ekwipunku*{/i}"

            tata "Masz tu małe kieszonkowe i baw się dziś dobrze!"

            luszcz "Dzięki tate, tak zrobię"

            hide tata
            show luszcz neutral at center

            luszcz "(Ehhhh, no cóż chyba będzie trzeba udać się na ten głópi bal...)"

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
    
    label bal2:
        $ timer = 9870
        stop music
        scene bg black with fade

        $ renpy.pause(0.5)

        scene bg bal1 with fade
        play music "audio/music/bal.mp3"
        $ renpy.music.set_volume(0.25, delay=0.3)
        show luszcz bal at slightleft
        show tata neutral at slightright

        luszcz "Łooo, tatek nie mówiłeś, że to aż tak ekstrawagancko będzie!"

        tata "No widzisz synek, ma się układy (cała Skała została zaproszona btw)"

        luszcz "(hmmm może jednak ten Bal nie będzie taki zły...)"

        tata "To co wchodzimy?"

        scene bg bal2 with fade
        $ renpy.music.set_volume(0.5, delay=0.3)
        show luszcz bal at slightleft
        show tata neutral at slightright

        luszcz "Dobry Wieczór wszystkim!!!!!!"

        show shinobu neutral at center
        show luszcz bal at left
        show tata neutral at right

        shinobu "Nie drzyj japy tak, nie jesteś tutaj sam!"

        luszcz "O jezu tate, nie mówiłeś, że lecimy na wyspę!!!"

        luszcz "O kurczaczki eeee yyy ile masz lat piękna?"
        luszcz "Albo nie chwila, nie odpowiadaj, lepiej żebym nie wiedział, by móc się bronić w sądzie, że ja nie chcioł ja nie wiedział!"

        shinobu "Jezus maria kolejny pedofil się znalazł!"
        shinobu "Wszyscy chłopcy w twoim wieku tak reagują, gdy widzą LEKKO niższą kobietę?"

        luszcz "jak to wszyscy?"

        shinobu "A i tak dla twojej świadomości to ja mam ponad 500 lat!"

        luszcz "WHAT??? 🤯🤯🤯"

        show shinobu neutral right

        shinobu "Panie tato Łuszcza, Pana na pańskie miejsce odprowadzi moja hmmmm “przyjaciółka” Akane."

        show shinobu neutral right:
            xalign 0.35
            yalign 1.0
        show akane neutral:
            xalign 0.65
            yalign 1.0
        show luszcz bal at left
        show tata neutral at right

        akane "Dzień dobry, to ja pana odprowadzę na miejsce."

        tata "To będzie zaszczyt."
        tata "Synu, nie nabrój niczego, jasne?"

        luszcz "Tak tato, nic nie narozrabiam."

        tata "Dobrze"
        tata "Możemy iść"

        hide tata
        hide akane 

        show shinobu neutral at slightright
        show luszcz bal at slightleft

        shinobu "No cóż, mi przypada “zaszczyt” odprowadzenia CIEBIE do miejsca, bo mój pan stwierdził, że przez mój wygląd świetnie nadam się do NIAŃCZENIA DZIECI"

        luszcz "..."
        luszcz "sory pani loli, ale ja nie rozróżniam loli od dzieci..."

        shinobu "Idź nie gadaj!"

        scene bg black with fade
        scene bg bal3 with fade
        $ renpy.music.set_volume(1.0, delay=0.3)

        if eminem_sojusznik == 1:
            $ stol += 1
            show eminem stol zorder 10

        if kazuma_social_link >= 1 and kazuma_social_link < 3 or kazuma_sojusznik == 1:
            $ stol += 1
            show kazuma stol zorder 9

        if yusuke_social_link >= 1 and yusuke_social_link < 6:
            $ stol += 1
            show yusuke stol zorder 8

        if zyd_sojusznik == 1:
            $ stol += 1
            show zyd stol zorder 7

        if urban_sojusznik == 1:
            $ stol += 1
            show urban stol zorder 6

        if tarczownik_sojusznik == 1:
            $ stol += 1
            show tarczownik stol zorder 5
        
        show luszcz bal zorder 12 at left
        show shinobu neutral zorder 12 at center

        shinobu "Te pedofil"

        luszcz "co?"

        shinobu "Gówno"
        shinobu "To po pierwsze"
        shinobu "A po drugie"
        shinobu "To twoje miejsce"

        if stol == 0:
            luszcz "Emmmm, a yyy kto będzie siedział przy tym stole oprócz mnie?"

            shinobu "nikt, ha ha ha jesteś takim przegrywem, że nie masz przyjaciół więc siedzisz sam XD XD XD"

            luszcz "smutne"

            shinobu "smutne, ale prawdziwe"

            luszcz "..."

            shinobu "dobra to ja spadam, nie zepsuj niczego!"

            luszcz "yhym"

            hide shinobu
            show luszcz bal zorder 12 at slightleft    

            luszcz "No cóż chyba nie pozostaje mi nic innego jak usiąść"

            hide luszcz bal

            show luszcz stol zorder 11

            luszcz "..."
            luszcz "..."
            luszcz "..."
            luszcz "..."
            luszcz "..."
            luszcz "on nie mógł wiedzieć..."
            luszcz "..."
            luszcz "..."
            luszcz "..."
            luszcz "..."
            luszcz "..."
            luszcz "gdyby wiedział to by powstrzymał przecież..."
            luszcz "..."
            luszcz "..."
            luszcz "..."
            luszcz "..."
            luszcz "..."
            luszcz "..."
            luszcz "Tak! Adolf Hitler jest niewinny!"

            $ renpy.music.set_volume(0.0, delay=0.3)
            scene bg black with fade
            "{i}*15 minut później*{/i}"
            $ timer += 15

            scene bg bal3 with fade
            $ renpy.music.set_volume(1.0, delay=0.3)
            show luszcz stol zorder 11

            luszcz "Stalin pewnie też nie wiedział..."

            luszcz "..."

            play sound "audio/sfx/mik.mp3"

            shinobu "Hmmm, raz, dwa, trzy, raz, dwa trzy"
            shinobu "dobra mikrofon działa"
            shinobu "Halo, halo cwele, ruszcie swoje spasione dupska, bo za chwilę mój mistrz wygłosi przemowę!!!"

            nikt "Shinobu! Co mówiłem!?!? Nie możesz tak traktować naszych szanownych gości"

            shinobu "ahhh ale"

            nikt "Bez ale mi tu tylko zaproś ich tak jak powinnaś"

            shinobu "no okeej"

            shinobu "eee to więc"
            shinobu "Zapraszam was niezwykle serdecznie nasi szanowni goście na rozpoczęcie balu do sali balowej, która jest na prawo od sali jadalnej, w której się zapewne znajdujecie wy spasione tłuste..."
            
            nikt "Shinobu!!!"

            shinobu "No tak, wiem wiem"
            shinobu "...gdzie się znajdujecie nasi najszanowniejsi goście ❤️!"
            shinobu "Mój Pan wygłosi tam przemówienie po, którym wszyscy będziecie płakać, bo jak nie..."

            nikt "Dobrze już, już wystraczy"

            all "..."

            luszcz "..."
            luszcz "No cóż, czas się udać na rozpoczęcie Balu!"
    
        else:
            if stol == 1:
                if eminem_sojusznik == 1:
                    luszcz "Hej Cid!"

                    cid "Cześć Łuszczu"

                if kazuma_social_link >= 1 and kazuma_social_link < 3 or kazuma_sojusznik == 1:
                    luszcz "Hej Kazuma!"

                    kazuma "Nazywam się Kazuma."

                if yusuke_social_link >= 1 and yusuke_social_link < 6:
                    luszcz "Hej Yusuke!"

                    yusuke "Witaj Łuszczu"

                if zyd_sojusznik == 1:
                    luszcz "Szalom alejchem!"

                    zyd "Alejchem szalom"

                if urban_sojusznik == 1:
                    luszcz "Cześć Urban!"

                    urban "Witam Łuszczu"

                if tarczownik_sojusznik == 1:
                    luszcz "Hej Naofumi!"

                    tarczownik "Witam Łuszczu"
                
                shinobu "no to ja sobie spadam, naura"
                hide shinobu
                show luszcz bal zorder 12 at slightleft  

                luszcz "Emmm to ja sobie usiąde..."

                hide luszcz bal

                show luszcz stol zorder 11  

                luszcz "Ohhh, od razu wygodniej"

                if eminem_sojusznik == 1:
                    luszcz "To mów Cid co tam u Ciebie!?"

                    cid "A po staremu!"
                    cid "Ręki jak nie było tak nie ma."

                    luszcz "Jezu aaaa sory sory sory ja nie chciał, nie bądź już taki wież ze cie mega lubie i nie zrobiłbym czegos takiego specjalnie!?!?!?!??!"

                    cid "Yhy napewno"

                    cid "(A mialem być nareszcie niepokonany... po tylu latach treningu)"

                    luszcz "sory, przepraszam"

                    cid "Nie no stary wszystko jest git"

                    luszcz "TAK?"

                    cid "NIE!"

                    luszcz "..."

                    cid "..."

                if kazuma_social_link >= 1 and kazuma_social_link < 3 or kazuma_sojusznik == 1:
                    luszcz "To mów Kazuma co tam u Ciebie!?"
                    luszcz "Gonił cię urząd skarbowy od naszego ostatniego spotkania?"

                    kazuma "Emmm, naszczęście nie"

                    luszcz "To świetnie wieźci!"
                    luszcz "A kiedy się wyprowadzasz?"

                    kazuma "emmm no nie wiem no daj jeszcze chwilke"

                    luszcz "Kazuma! Jesteś dorosłym mężczyzną i musisz w końcu wyprowadzić się na swoje!"

                    kazuma "Tak wiem tatooo"

                if yusuke_social_link >= 1 and yusuke_social_link < 6:
                    luszcz "To mów Yusuke co tam u Ciebie!?"

                    yusuke "Maluje obraz!"

                    luszcz "To wiem, a coś innego robisz?"

                    yusuke "Emmmm maluje obraz?"

                    luszcz "A coś innego OPRÓCZ MALOWANIA robisz!?"

                    yusuke "hmmmmmm"

                    luszcz "..?"

                    yusuke "Wiem! Już wiem co robię innego!"

                    luszcz "co?"

                    yusuke "Myślę!"

                    luszcz "Oooo a nad czym myślisz?"

                    yusuke "Nad obrazem!!!"

                    luszcz "japididi!"

                if zyd_sojusznik == 1:
                    luszcz "To mów Żydzie co tam u Ciebie!?"
                    luszcz "Prześladują cię narodowcy?"

                    zyd "Ahhh czasami się zdaża..."
                    zyd "I pan Braun groźnie na mnie patrzy, gdy mijam go na ulicy..."
                    zyd "I raz jak się modliłem to dzieci zaczeły mnie obrzucać gównem"
                    zyd "O o i była też taka sytuacja, że kilku kiboli powiesiło mnie na szaliku pod mostem i wisiałem tak przez kilka dni i dopiero mega wichura mnie zwiała."
                    zyd "A i byłbym zapomniał, kiedyś jeszcze taki Niemiec..."

                    luszcz "DOŚĆ!"
                    luszcz "Nie ja już nie chce słuchać"

                    zyd "..."

                    luszcz "..."

                if urban_sojusznik == 1:
                    $ urban_spotkanie = 1
                    luszcz "To mów Urban co tam u Ciebie!?"

                    urban "Ahh w porządeczku!"
                    urban "Od kiedy umarli moi przeciwnicy z PZPRu moje wpływy drastycznie wzrosły"
                    urban "Nawet ostatnio udało mi się przeprowadzić moją właśną osobistą czystkę w partii!"

                    luszcz "Eeee gratuluje, jej ale super!"
                    luszcz "A jakieś plany na przyszłość?"

                    urban "Ależ oczywiście!"
                    urban "Planuję odmłodzenie kadr, aby zwiększyc konkurencyjność PRL (i zwiększyc moje wpływy)"
                    urban "Oraz planuję rozszerzyć jego wpływy!"

                    urban "A właśnie, co do tego to ma do Ciebie sprawę."
                    
                    luszcz "Jaką?"

                    urban "Nie tutaj, przyjdź po 1 w nocy do toalety to to obgadamy"

                    luszcz "Oke doke, spróbuję nie zapomnieć"

                    urban "Trzymam cię za słowo"

                    luszcz "..."

                    urban "..."

                if tarczownik_sojusznik == 1:
                    luszcz "To mów Naofumi co tam u Ciebie!?"

                    tarczownik "nic mój piesek nadal nie wrócił, a życie nie ma sensu"

                    luszcz "oj tam, oj tam nie może być tak źle"

                    tarczownik "każdego wieczoru przed spaniem wyciągam gnata i przykładam go sobie do głowy mając nadzieję, że mój palec się ześlizgnie i zakończy me bezwartościowe życie "

                    luszcz "Jezus maria!"
                    luszcz "Aeeee próbowałeś z tym iść do terapeuty!?"

                    tarczownik "kiedyś byłem u terapeuty z jakąś inną sprawą, ale po 3 wspólnych sesjach znaleźli go martwego we własnym mieszkaniu"
                    tarczownik "prawdopodbnie popelnił seppuku kręgosłupem swojego dziecka, które wcześniej zabił"
                    
                    luszcz "Japierdole"
                    luszcz "Ja nie chcę tu być"

                    tarczownik "A i zapomniałem dodać, że..."
                
                $ renpy.music.set_volume(0.0, delay=0.3)
                scene bg black with fade
                "{i}*15 minut później*{/i}"
                $ timer += 15

                scene bg bal3 with fade
                show luszcz stol zorder 11
                if eminem_sojusznik == 1:
                    show eminem stol zorder 10

                if kazuma_social_link >= 1 and kazuma_social_link < 3 or kazuma_sojusznik == 1:
                    show kazuma stol zorder 9

                if yusuke_social_link >= 1 and yusuke_social_link < 6:
                    show yusuke stol zorder 8

                if zyd_sojusznik == 1:
                    show zyd stol zorder 7

                if urban_sojusznik == 1:
                    show urban stol zorder 6

                if tarczownik_sojusznik == 1:
                    show tarczownik stol zorder 5

                $ renpy.music.set_volume(1.0, delay=0.3)

                        
                luszcz "(Emmmm zaczynają już oni te impreze czy co)"
                luszcz "(ja już nie chcem tótaj siedźiedź)"

                play sound "audio/sfx/mik.mp3"

                shinobu "Hmmm, raz, dwa, trzy, raz, dwa trzy"
                shinobu "dobra mikrofon działa"

                shinobu "Halo, halo cwele, ruszcie swoje spasione dupska, bo za chwilę mój mistrz wygłosi przemowę!!!"

                nikt "Shinobu! Co mówiłem!?!? Nie możesz tak traktować naszych szanownych gości"

                shinobu "ahhh ale"

                nikt "Bez ale mi tu tylko zaproś ich tak jak powinnaś"

                shinobu "no okeej"

                shinobu "eee to więc"
                shinobu "Zapraszam was niezwykle serdecznie nasi szanowni goście na rozpoczęcie balu do sali balowej, która jest na prawo od sali jadalnej, w której się zapewne znajdujecie wy spasione tłuste..."
                
                nikt "Shinobu!!!"

                shinobu "No tak, wiem wiem"
                shinobu "...gdzie się znajdujecie nasi najszanowniejsi goście ❤️!"
                shinobu "Mój Pan wygłosi tam przemówienie po, którym wszyscy będziecie płakać, bo jak nie..."

                nikt "Dobrze już, już wystraczy"

                all "..."

                luszcz "..."
                luszcz "No cóż, czas się udać na rozpoczęcie Balu!"

            else:
                luszcz "Hej chłopaki!"

                if eminem_sojusznik == 1:
                    cid "Cześć Łuszczu"

                if kazuma_social_link >= 1 and kazuma_social_link < 3 or kazuma_sojusznik == 1:
                    kazuma "Hejo Łuszczu"

                if yusuke_social_link >= 1 and yusuke_social_link < 6:
                    yusuke "Witaj Łuszczu"

                if zyd_sojusznik == 1:
                    zyd "Szalom alejchem!"

                if urban_sojusznik == 1:
                    urban "Witam Łuszczu"

                if tarczownik_sojusznik == 1:
                    tarczownik "Hej Łuszczu"
                
                shinobu "no to ja sobie spadam, naura"
                hide shinobu
                show luszcz bal zorder 12 at slightleft    

                luszcz "Emmm to ja sobie usiąde..."

                hide luszcz bal

                show luszcz stol zorder 11  

                luszcz "Ohhh, od razu wygodniej"
                luszcz "..."
                luszcz "(Z kim tu pogadać?)"

                label gadanko:
                    menu:
                        "{b}Z kim pogadać?{/b}"

                        "{b}Cid{/b}" if eminem_sojusznik == 1 and eminem_gadka == 0:
                            $ eminem_gadka = 1
                            $ gadka += 1
                            luszcz "To mów Cid co tam u Ciebie!?"

                            cid "A po staremu!"
                            cid "Ręki jak nie było tak nie ma."

                            luszcz "Jezu aaaa sory sory sory ja nie chciał, nie bądź już taki wież ze cie mega lubie i nie zrobiłbym czegos takiego specjalnie!?!?!?!??!"

                            cid "Yhy napewno"

                            cid "(A mialem być nareszcie niepokonany... po tylu latach treningu)"

                            luszcz "sory, przepraszam"

                            cid "Nie no stary wszystko jest git"

                            luszcz "TAK?"

                            cid "NIE!"

                            luszcz "..."

                            cid "..."

                            if gadka == 3 or gadka == 2 and stol == 2:
                                jump pogadka
                            else:
                                jump gadanko


                        "{b}Kazuma{/b}"if kazuma_social_link >= 1 and kazuma_social_link < 3 and kazuma_gadka == 0 or kazuma_sojusznik == 1 and kazuma_gadka == 0:
                            $ kazuma_gadka = 1
                            $ gadka += 1

                            luszcz "To mów Kazuma co tam u Ciebie!?"
                            luszcz "Gonił cię urząd skarbowy od naszego ostatniego spotkania?"

                            kazuma "Emmm, naszczęście nie"

                            luszcz "To świetnie wieźci!"
                            luszcz "A kiedy się wyprowadzasz?"

                            kazuma "emmm no nie wiem no daj jeszcze chwilke"

                            luszcz "Kazuma! Jesteś dorosłym mężczyzną i musisz w końcu wyprowadzić się na swoje!"

                            kazuma "Tak wiem tatooo"

                            if gadka == 3 or gadka == 2 and stol == 2:
                                jump pogadka
                            else:
                                luszcz "..."
                                kazuma "..."
                                jump gadanko

                        "{b}Yusuke{/b}" if yusuke_social_link >= 1 and yusuke_social_link < 6 and yusuke_gadka == 0:
                            $ yusuke_gadka = 1
                            $ gadka += 1
                            luszcz "To mów Yusuke co tam u Ciebie!?"

                            yusuke "Maluje obraz!"

                            luszcz "To wiem, a coś innego robisz?"

                            yusuke "Emmmm maluje obraz?"

                            luszcz "A coś innego OPRÓCZ MALOWANIA robisz!?"

                            yusuke "hmmmmmm"

                            luszcz "..?"

                            yusuke "Wiem! Już wiem co robię innego!"

                            luszcz "co?"

                            yusuke "Myślę!"

                            luszcz "Oooo a nad czym myślisz?"

                            yusuke "Nad obrazem!!!"

                            luszcz "japididi!"

                            if gadka == 3 or gadka == 2 and stol == 2:
                                jump pogadka
                            else:
                                yusuke "..."
                                luszcz "..."
                                jump gadanko
                        
                        "{b}Żyd{/b}" if zyd_sojusznik == 1 and zyd_gadka == 0:
                            $ zyd_gadka = 1
                            $ gadka += 1
                            luszcz "To mów Żydzie co tam u Ciebie!?"
                            luszcz "Prześladują cię narodowcy?"

                            zyd "Ahhh czasami się zdaża..."
                            zyd "I pan Braun groźnie na mnie patrzy, gdy mijam go na ulicy..."
                            zyd "I raz jak się modliłem to dzieci zaczeły mnie obrzucać gównem"
                            zyd "O o i była też taka sytuacja, że kilku kiboli powiesiło mnie na szaliku pod mostem i wisiałem tak przez kilka dni i dopiero mega wichura mnie zwiała."
                            zyd "A i byłbym zapomniał, kiedyś jeszcze taki Niemiec..."

                            luszcz "DOŚĆ!"
                            luszcz "Nie ja już nie chce słuchać"

                            zyd "..."

                            luszcz "..."

                            if gadka == 3 or gadka == 2 and stol == 2:
                                jump pogadka
                            else:
                                jump gadanko
                        
                        "{b}Urban{/b}" if urban_sojusznik == 1 and urban_gadka == 0:
                            $ urban_gadka = 1
                            $ gadka += 1
                            $ urban_spotkanie = 1
                            luszcz "To mów Urban co tam u Ciebie!?"

                            urban "Ahh w porządeczku!"
                            urban "Od kiedy umarli moi przeciwnicy z PZPRu moje wpływy drastycznie wzrosły"
                            urban "Nawet ostatnio udało mi się przeprowadzić moją właśną osobistą czystkę w partii!"

                            luszcz "Eeee gratuluje, jej ale super!"
                            luszcz "A jakieś plany na przyszłość?"

                            urban "Ależ oczywiście!"
                            urban "Planuję odmłodzenie kadr, aby zwiększyc konkurencyjność PRL (i zwiększyc moje wpływy)"
                            urban "Oraz planuję rozszerzyć jego wpływy!"

                            urban "A właśnie, co do tego to ma do Ciebie sprawę."
                            
                            luszcz "Jaką?"

                            urban "Nie tutaj, przyjdź po 1 w nocy do toalety to to obgadamy"

                            luszcz "Oke doke, spróbuję nie zapomnieć"

                            urban "Trzymam cię za słowo"

                            luszcz "..."

                            urban "..."

                            if gadka == 3 or gadka == 2 and stol == 2:
                                jump pogadka
                            else:
                                jump gadanko
                        
                        "{b}Naofumi{/b}" if tarczownik_sojusznik == 1 and tarczownik_gadka == 0:
                            $ tarczownik_gadka = 1
                            $ gadka += 1

                            luszcz "To mów Naofumi co tam u Ciebie!?"

                            tarczownik "nic mój piesek nadal nie wrócił, a życie nie ma sensu"

                            luszcz "oj tam, oj tam nie może być tak źle"

                            tarczownik "każdego wieczoru przed spaniem wyciągam gnata i przykładam go sobie do głowy mając nadzieję, że mój palec się ześlizgnie i zakończy me bezwartościowe życie "

                            luszcz "Jezus maria!"
                            luszcz "Aeeee próbowałeś z tym iść do terapeuty!?"

                            tarczownik "kiedyś byłem u terapeuty z jakąś inną sprawą, ale po 3 wspólnych sesjach znaleźli go martwego we własnym mieszkaniu"
                            tarczownik "prawdopodbnie popelnił seppuku kręgosłupem swojego dziecka, które wcześniej zabił"
                            
                            luszcz "Japierdole"
                            luszcz "(Ja nie chcę tu być)"

                            tarczownik "A i zapomniałem dodać, że..."

                            if gadka == 3 or gadka == 2 and stol == 2:
                                jump pogadka
                            else:
                                luszcz "DOŚĆ!"

                                tarczownik "..."
                                jump gadanko
                    

                label pogadka:
                    $ renpy.music.set_volume(0.0, delay=0.3)
                    scene bg black with fade
                    "{i}*15 minut później*{/i}"
                    $ timer += 15

                    scene bg bal3 with fade
                    show luszcz stol zorder 11
                    if eminem_sojusznik == 1:
                        show eminem stol zorder 10

                    if kazuma_social_link >= 1 and kazuma_social_link < 3 or kazuma_sojusznik == 1:
                        show kazuma stol zorder 9

                    if yusuke_social_link >= 1 and yusuke_social_link < 6:
                        show yusuke stol zorder 8

                    if zyd_sojusznik == 1:
                        show zyd stol zorder 7

                    if urban_sojusznik == 1:
                        show urban stol zorder 6

                    if tarczownik_sojusznik == 1:
                        show tarczownik stol zorder 5

                    $ renpy.music.set_volume(1.0, delay=0.3)

                            
                    luszcz "(Emmmm zaczynają już oni te impreze czy co)"
                    luszcz "(ja już nie chcem tótaj siedźiedź)"

                    play sound "audio/sfx/mik.mp3"

                    shinobu "Hmmm, raz, dwa, trzy, raz, dwa trzy"
                    shinobu "dobra mikrofon działa"

                    shinobu "Halo, halo cwele, ruszcie swoje spasione dupska, bo za chwilę mój mistrz wygłosi przemowę!!!"

                    nikt "Shinobu! Co mówiłem!?!? Nie możesz tak traktować naszych szanownych gości"

                    shinobu "ahhh ale"

                    nikt "Bez ale mi tu tylko zaproś ich tak jak powinnaś"

                    shinobu "no okeej"

                    shinobu "eee to więc"
                    shinobu "Zapraszam was niezwykle serdecznie nasi szanowni goście na rozpoczęcie balu do sali balowej, która jest na prawo od sali jadalnej, w której się zapewne znajdujecie wy spasione tłuste..."
                    
                    nikt "Shinobu!!!"

                    shinobu "No tak, wiem wiem"
                    shinobu "...gdzie się znajdujecie nasi najszanowniejsi goście ❤️!"
                    shinobu "Mój Pan wygłosi tam przemówienie po, którym wszyscy będziecie płakać, bo jak nie..."

                    nikt "Dobrze już, już wystraczy"

                    all "..."

                    luszcz "..."
                    luszcz "No cóż, czas się udać na rozpoczęcie Balu!"

        scene bg bal4 with fade
        if stol == 0:
            show luszcz bal zorder 12 at center
        else:
            if stol == 1:
                show luszcz bal zorder 12 at slightleft

                if eminem_sojusznik == 1:
                    show eminem neutral zorder 5 at slightright

                if kazuma_social_link >= 1 and kazuma_social_link < 3 or kazuma_sojusznik == 1:
                    show kazuma neutral zorder 5 at slightright

                if yusuke_social_link >= 1 and yusuke_social_link < 6:
                    show yusuke neutral right zorder 5 at slightright

                if zyd_sojusznik == 1:
                    show zyd neutral right zorder 5 at slightright

                if urban_sojusznik == 1:
                    show urban neutral zorder 5 at slightright

                if tarczownik_sojusznik == 1:
                    show tarczownik neutral right zorder 5 at slightright
                
            else:
                show luszcz bal zorder 12 at center
                $ l1 = 0

                if eminem_sojusznik == 1:
                    $ l1 += 1
                    show eminem neutral zorder 5 at right

                if kazuma_social_link >= 1 and kazuma_social_link < 3 or kazuma_sojusznik == 1:
                    if l1 == 0:
                        show kazuma neutral zorder 5 at right
                    else:
                        if l1 == 1:    
                            show kazuma neutral right zorder 5 at left
                    $ l1 += 1

                if yusuke_social_link >= 1 and yusuke_social_link < 6:
                    if l1 == 0:
                        show yusuke neutral right zorder 5 at right
                    else:
                        if l1 == 1:    
                            show yusuke neutral zorder 5 at left
                        
                        else:
                            if l1 == 2:    
                                show yusuke neutral right zorder 3 at slightright  
                    $ l1 += 1

                if zyd_sojusznik == 1:
                    if l1 == 0:
                        show zyd neutral right zorder 5 at right
                    else:
                        if l1 == 1:    
                            show zyd neutral zorder 5 at left
                        
                        else:
                            if l1 == 2:    
                                show zyd neutral right zorder 3 at slightright
                            else:
                                if l1 == 3:    
                                    show zyd neutral zorder 3 at slightleft
                    
                    $ l1 += 1

                if urban_sojusznik == 1:
                    if l1 == 0:
                        show urban neutral zorder 5 at right
                    else:
                        if l1 == 1:    
                            show urban neutral right zorder 5 at left
                        
                        else:
                            if l1 == 2:    
                                show urban neutral zorder 3 at slightright
                            else:
                                if l1 == 3:    
                                    show urban neutral right zorder 3 at slightleft   
                    $ l1 += 1

                if tarczownik_sojusznik == 1:
                    if l1 == 0:
                        show tarczownik neutral right zorder 5 at right
                    else:
                        if l1 == 1:    
                            show tarczownik neutral zorder 5 at left
                        
                        else:
                            if l1 == 2:    
                                show tarczownik neutral right zorder 3 at slightright
                            else:
                                if l1 == 3:    
                                    show tarczownik neutral zorder 3 at slightleft
                    $ l1 += 1
        
        if stol == 0:
            luszcz "Łooo, ale duża sala"
            luszcz "ciekawe, czy Trump, będzie miał większą..."
            luszcz "..."
            luszcz "..."
            luszcz "..."
            luszcz "zaczną bo troche nudy"
            luszcz "..."
            luszcz "..."
            luszcz "..."
            luszcz "halooo dzisiaj?"

            play sound "audio/sfx/mik.mp3"

            shinobu "raz, dwa, trzy, raz, dwa, trzy!"

            luszcz "nareszcie!"

            shinobu "wszystko działa mistrzu, zaczynajmy!"

        else:
            if stol == 1:
                luszcz "Łooo, ale duża sala"
                luszcz "ciekawe, czy Trump, będzie miał większą..."

                if eminem_sojusznik == 1:
                    cid "pewnie tak choć i tak ta sala robi wrażenie"
                    cid "Mógłbym tu się bawić w eminecje w cieniu i zapraszać jakiś ważnych ludzi na spotkania czy coś"

                    luszcz "Nooo to, by było cool"

                    cid "edgy!"

                    luszcz "Tak dokładnie to słowo chciałem użyć!"
                    luszcz "edgy"

                    cid "..."
                    luszcz "..."
                    luszcz "niech zaczną bo troche nudy"

                    cid "real"

                    luszcz "..."
                    luszcz "..."
                    luszcz "..."
                    luszcz "halooo dzisiaj?"

                    play sound "audio/sfx/mik.mp3"

                    shinobu "raz, dwa, trzy, raz, dwa, trzy!"

                    luszcz "nareszcie!"

                    shinobu "wszystko działa mistrzu, zaczynajmy!"

                if kazuma_social_link >= 1 and kazuma_social_link < 3 or kazuma_sojusznik == 1:
                    kazuma "Ahhhh taka sala to by pokryła moje długi i to kilkaset razy..."
                    kazuma "A gdybym coś ukradł..."

                    luszcz "Kazuma! Zachowuj się!"

                    kazuma "tylko głośno myślę"

                    luszcz "To pomyśl o czymś innym!"

                    kazuma "..."
                    kazuma "..."

                    kazuma "Długo jeszcze!?"

                    luszcz "Mnie się pytasz!? Skąd mam wiedzieć!?"

                    kazuma "jezu sory"
                    kazuma "tylko zadałem pytanie"

                    kazuma "..."
                    kazuma "..."
                    kazuma "..."

                    play sound "audio/sfx/mik.mp3"

                    shinobu "raz, dwa, trzy, raz, dwa, trzy!"

                    luszcz "nareszcie!"

                    shinobu "wszystko działa mistrzu, zaczynajmy!"

                if yusuke_social_link >= 1 and yusuke_social_link < 6:
                    yusuke "Ahhh, oby potrzebował do niej artystów!"
                    yusuke "Od razu, bym wyjechał do Ameryki!"

                    luszcz "Fuj Ameryka"

                    yusuke "No jest fuj to prawda"

                    yusuke "Ale posiadanie własnego dzieła w Białym Domu!?!?"

                    luszcz "Nie wiem czy to warte tej ceny..."
                    luszcz "btw to się nie wydarzy, więc cała dyskusja jest bezowocna"

                    yusuke "smutne"

                    luszcz "smutne, ale prawdziwe"

                    yusuke "..."

                    luszcz "..."
                    luszcz "Może, by zaczeli czy coś?"
                    
                    yusuke "true, niech już to zaczną i pozwolą mi malować"

                    luszcz "Bedziesz malował przemówienie!?"

                    yusuke "No tak! Przecież to taki podniosły moment!"

                    luszcz "wtf, w sensie rub co chceż"

                    yusuke "Dzięki mistrzu!"

                    luszcz "..."

                    yusuke "..."

                    luszcz "halooo dzisiaj?"

                    play sound "audio/sfx/mik.mp3"

                    shinobu "raz, dwa, trzy, raz, dwa, trzy!"

                    luszcz "nareszcie!"

                    shinobu "wszystko działa mistrzu, zaczynajmy!"

                if zyd_sojusznik == 1:
                    zyd "Tyle pieniędzy, tyle pieniędzy na niego pójdzie!"
                    zyd "Ja bym je zainwestował!"
                    zyd "A nie wydawał na takie głupoty!"

                    luszcz "Dobrze gadasz, ja też"

                    zyd "Przecież jak chce robić imprezy to ma już od tego wyspę!"

                    luszcz "Dokładnie tak! Mega relujesz Żydzie!"

                    zyd "A po za tym, a po za tym..."

                    luszcz "A po za tym?"

                    zyd "a po za tym mam bombę i się zaraz wysadzę w imię państwa Izrael!"

                    luszcz "Jezus maria, gdzie?"

                    zyd "W dupie"

                    luszcz "Oddawaj ją natychmiast!"

                    zyd "Przykro mi, ale jeśli będziesz chciał mnie powstrzymać to musisz to zrobić własnoręcznie!"

                    luszcz "Awhhh shit!"

                    $ renpy.music.set_volume(0.0, delay=0.3)
                    scene bg black with fade
                    $ bomba = 2
                    "{i}Łuszczu ściągnął spodnie Żyda i wyciągnął z jego dupy bombę, a następnie ją rozbroił i włożył do swojej{/i}"

                    scene bg bal4 with fade
                    $ renpy.music.set_volume(1.0, delay=0.3)
                    show luszcz bal zorder 12 at slightleft
                    show zyd neutral right zorder 5 at slightright

                    luszcz "Ahhh, jak dobrze"

                    zyd "No mówiłem, że dobrze!"

                    luszcz "Ty już lepiej nic nie mów!"

                    zyd "..."

                    luszcz "..."

                    play sound "audio/sfx/mik.mp3"

                    shinobu "raz, dwa, trzy, raz, dwa, trzy!"

                    luszcz "nareszcie!"

                    shinobu "wszystko działa mistrzu, zaczynajmy!"

                if urban_sojusznik == 1:
                    urban "Za starego dobrego PRL my też mieliśmy takie sale!"
                    urban "I organizowaliśmy sobie na nich bankiety"
                    urban "A potem wchodziła tajna policja i aresztowała tych, którzy zostali uznani za wrogów"
                    urban "No, ale jak to mówią ”Bez ryzyka nie ma zabawy”"

                    luszcz "he he..."
                    luszcz "A znasz taką gre planszową Ryzyko?"

                    urban "Nie, a co?"

                    luszcz "A no bo tam właśnie też się pozbywa wrogów"
                    luszcz "i jest ryzyko"
                    luszcz "i trzeba byc śliskim"

                    urban "crazy"
                    urban "musimy kiedyś zagrać"

                    luszcz "no"

                    urban "..."

                    luszcz "..."

                    play sound "audio/sfx/mik.mp3"

                    shinobu "raz, dwa, trzy, raz, dwa, trzy!"

                    luszcz "nareszcie!"

                    shinobu "wszystko działa mistrzu, zaczynajmy!"

                if tarczownik_sojusznik == 1:
                    tarczownik "Nie wiem skąd mam wiedzieć"
                    tarczownik "Tak szczerze to ten cały Trump mnie gówno obchodzi!"

                    luszcz "ostro"
                    luszcz "tak kociaki lubią najbardziej"

                    tarczownik "..!?"

                    luszcz "nieważne"

                    tarczownik "..."

                    luszcz "..."

                    tarczownik "..."

                    luszcz "..."

                    luszcz "niech zaczną bo troche nudy"

                    tarczownik "no niech zaczną"

                    luszcz "..."
                    luszcz "..."
                    luszcz "..."
                    luszcz "halooo dzisiaj?"

                    play sound "audio/sfx/mik.mp3"

                    shinobu "raz, dwa, trzy, raz, dwa, trzy!"

                    luszcz "nareszcie!"

                    shinobu "wszystko działa mistrzu, zaczynajmy!"
            
            else:
                luszcz "Łooo, ale duża sala"

                if eminem_sojusznik == 1:
                    cid "..."

                if kazuma_social_link >= 1 and kazuma_social_link < 3 or kazuma_sojusznik == 1:
                    kazuma "..."

                if yusuke_social_link >= 1 and yusuke_social_link < 6:
                    yusuke "..."

                if zyd_sojusznik == 1:
                    zyd "..."

                if urban_sojusznik == 1:
                    urban "..."

                if tarczownik_sojusznik == 1:
                    tarczownik "..."
                
                luszcz "(hmmmm, powinienem wybrać z kim chce pogadać)"
                menu:
                    "{b}Z kim pogadać?{/b}"

                    "{b}Cid{/b}" if eminem_sojusznik == 1:
                        hide yusuke
                        hide kazuma 
                        hide zyd
                        hide urban 
                        hide tarczownik 
                        show luszcz bal at slightleft
                        show eminem neutral at slightright
                        luszcz "ciekawe, czy Trump, będzie miał większą salę?"

                        cid "pewnie tak choć i tak ta sala robi wrażenie"
                        cid "Mógłbym tu się bawić w eminecje w cieniu i zapraszać jakiś ważnych ludzi na spotkania czy coś"

                        luszcz "Nooo to, by było cool"

                        cid "edgy!"

                        luszcz "Tak dokładnie to słowo chciałem użyć!"
                        luszcz "edgy"

                        cid "..."
                        luszcz "..."
                        luszcz "niech zaczną bo troche nudy"

                        cid "real"

                        luszcz "..."
                        luszcz "..."
                        luszcz "..."
                        luszcz "halooo dzisiaj?"

                        play sound "audio/sfx/mik.mp3"

                        shinobu "raz, dwa, trzy, raz, dwa, trzy!"

                        luszcz "nareszcie!"

                        shinobu "wszystko działa mistrzu, zaczynajmy!"

                    "{b}Kazuma{/b}" if kazuma_social_link >= 1 and kazuma_social_link < 3 or kazuma_sojusznik == 1:
                        hide yusuke
                        hide eminem 
                        hide zyd
                        hide urban 
                        hide tarczownik 
                        show luszcz bal at slightleft
                        show kazuma neutral at slightright

                        luszcz "ciekawe, czy Trump, będzie miał większą salę?"

                        kazuma "Ahhhh taka sala to by pokryła moje długi i to kilkaset razy..."
                        kazuma "A gdybym coś ukradł..."

                        luszcz "Kazuma! Zachowuj się!"

                        kazuma "tylko głośno myślę"

                        luszcz "To pomyśl o czymś innym!"

                        kazuma "..."
                        kazuma "..."

                        kazuma "Długo jeszcze!?"

                        luszcz "Mnie się pytasz!? Skąd mam wiedzieć!?"

                        kazuma "jezu sory"
                        kazuma "tylko zadałem pytanie"

                        kazuma "..."
                        kazuma "..."
                        kazuma "..."

                        play sound "audio/sfx/mik.mp3"

                        shinobu "raz, dwa, trzy, raz, dwa, trzy!"

                        luszcz "nareszcie!"

                        shinobu "wszystko działa mistrzu, zaczynajmy!"

                    "{b}Yusuke{/b}" if yusuke_social_link >= 1 and yusuke_social_link < 6:
                        hide eminem
                        hide kazuma 
                        hide zyd
                        hide urban 
                        hide tarczownik 
                        show luszcz bal at slightleft
                        show yusuke neutral right at slightright

                        luszcz "ciekawe, czy Trump, będzie miał większą salę?"

                        yusuke "Ahhh, oby potrzebował do niej artystów!"
                        yusuke "Od razu, bym wyjechał do Ameryki!"

                        luszcz "Fuj Ameryka"

                        yusuke "No jest fuj to prawda"

                        yusuke "Ale posiadanie własnego dzieła w Białym Domu!?!?"

                        luszcz "Nie wiem czy to warte tej ceny..."
                        luszcz "btw to się nie wydarzy, więc cała dyskusja jest bezowocna"

                        yusuke "smutne"

                        luszcz "smutne, ale prawdziwe"

                        yusuke "..."

                        luszcz "..."
                        luszcz "Może, by zaczeli czy coś?"
                        
                        yusuke "true, niech już to zaczną i pozwolą mi malować"

                        luszcz "Bedziesz malował przemówienie!?"

                        yusuke "No tak! Przecież to taki podniosły moment!"

                        luszcz "wtf, w sensie rub co chceż"

                        yusuke "Dzięki mistrzu!"

                        luszcz "..."

                        yusuke "..."

                        luszcz "halooo dzisiaj?"

                        play sound "audio/sfx/mik.mp3"

                        shinobu "raz, dwa, trzy, raz, dwa, trzy!"

                        luszcz "nareszcie!"

                        shinobu "wszystko działa mistrzu, zaczynajmy!"
                    
                    "{b}Żyd{/b}" if zyd_sojusznik == 1:
                        hide eminem
                        hide kazuma 
                        hide yusuke
                        hide urban 
                        hide tarczownik 
                        show luszcz bal at slightleft
                        show zyd neutral right at slightright

                        luszcz "ciekawe, czy Trump, będzie miał większą salę?"

                        zyd "Tyle pieniędzy, tyle pieniędzy na niego pójdzie!"
                        zyd "Ja bym je zainwestował!"
                        zyd "A nie wydawał na takie głupoty!"

                        luszcz "Dobrze gadasz, ja też"

                        zyd "Przecież jak chce robić imprezy to ma już od tego wyspę!"

                        luszcz "Dokładnie tak! Mega relujesz Żydzie!"

                        zyd "A po za tym, a po za tym..."

                        luszcz "A po za tym!?"

                        zyd "a po za tym mam bombę i się zaraz wysadzę w imię państwa Izrael!"

                        luszcz "Jezus maria, gdzie?"

                        zyd "W dupie"

                        luszcz "Oddawaj ją natychmiast!"

                        zyd "Przykro mi, ale jeśli będziesz chciał mnie powstrzymać to musisz to zrobić własnoręcznie!"

                        luszcz "Awhhh shit!"

                        $ renpy.music.set_volume(0.0, delay=0.3)
                        scene bg black with fade
                        $ bomba = 2
                        "{i}Łuszczu ściągnął spodnie Żyda i wyciągnął z jego dupy bombę, a następnie ją rozbroił i włożył do swojej{/i}"

                        scene bg bal4 with fade
                        $ renpy.music.set_volume(1.0, delay=0.3)
                        show luszcz bal zorder 12 at slightleft
                        show zyd neutral right zorder 5 at slightright

                        luszcz "Ahhh, jak dobrze"

                        zyd "No mówiłem, że dobrze!"

                        luszcz "Ty już lepiej nic nie mów!"

                        zyd "..."

                        luszcz "..."

                        play sound "audio/sfx/mik.mp3"

                        shinobu "raz, dwa, trzy, raz, dwa, trzy!"

                        luszcz "nareszcie!"

                        shinobu "wszystko działa mistrzu, zaczynajmy!"
                    
                    "{b}Urban{/b}" if urban_sojusznik == 1:
                        hide eminem
                        hide kazuma 
                        hide zyd
                        hide yusuke 
                        hide tarczownik 
                        show luszcz bal at slightleft
                        show urban neutral at slightright

                        luszcz "ciekawe, czy Trump, będzie miał większą salę?"

                        urban "Za starego dobrego PRL my też mieliśmy takie sale!"
                        urban "I organizowaliśmy sobie na nich bankiety"
                        urban "A potem wchodziła tajna policja i aresztowała tych, którzy zostali uznani za wrogów"
                        urban "No, ale jak to mówią ”Bez ryzyka nie ma zabawy”"

                        luszcz "he he..."
                        luszcz "A znasz taką gre planszową Ryzyko?"

                        urban "Nie, a co?"

                        luszcz "A no bo tam właśnie też się pozbywa wrogów"
                        luszcz "i jest ryzyko"
                        luszcz "i trzeba byc śliskim"

                        urban "crazy"
                        urban "musimy kiedyś zagrać"

                        luszcz "no"

                        urban "..."

                        luszcz "..."

                        if urban_spotkanie == 0:
                            $ urban_spotkanie = 1
                            urban "Ej mam do Ciebie sprawę."

                            luszcz "Jaką?"

                            urban "nie tutaj"
                            urban "Przyjdź do kibla po 1 w nocy"

                            luszcz "spróbuję"

                        play sound "audio/sfx/mik.mp3"

                        shinobu "raz, dwa, trzy, raz, dwa, trzy!"

                        luszcz "nareszcie!"

                        shinobu "wszystko działa mistrzu, zaczynajmy!"
                    
                    "{b}Naofumi{/b}" if tarczownik_sojusznik == 1:
                        hide eminem
                        hide kazuma 
                        hide zyd
                        hide urban 
                        hide yusuke
                        show luszcz bal at slightleft
                        show tarczownik neutral at slightright

                        luszcz "ciekawe, czy Trump, będzie miał większą salę?"

                        tarczownik "Nie wiem skąd mam wiedzieć"
                        tarczownik "Tak szczerze to ten cały Trump mnie gówno obchodzi!"

                        luszcz "ostro"
                        luszcz "tak kociaki lubią najbardziej"

                        tarczownik "..!?"

                        luszcz "nieważne"

                        tarczownik "..."

                        luszcz "..."

                        tarczownik "..."

                        luszcz "..."

                        luszcz "niech zaczną bo troche nudy"

                        tarczownik "no niech zaczną"

                        luszcz "..."
                        luszcz "..."
                        luszcz "..."
                        luszcz "halooo dzisiaj?"

                        play sound "audio/sfx/mik.mp3"

                        shinobu "raz, dwa, trzy, raz, dwa, trzy!"

                        luszcz "nareszcie!"

                        shinobu "wszystko działa mistrzu, zaczynajmy!"

        scene bg bal5 with fade
        show shinobu neutral right at center
        shinobu "emmhmm proszę wszystkich o łaskawe zamknięcie japy!"

        nikt "!"

        shinobu "no o uciszenie się, jezu to samo"

        stop music

        shinobu "no"

        show eryk neutral at right 

        eryk "zaczynajmny w takim razie"

        show eryk neutral at center
        show shinobu neutral right at left 

        eryk "Szanowni Państwo!"
        eryk "Witam was serdecznie na Balu Ambosadora Japonii w Polsce!"

        play sound "audio/sfx/klask.mp3"

        all "brawo, brawo, brawo"

        eryk "Zorganizowanie tego Balu oraz zaproszenie na niego mieszkańców tak znakomitego miasta jak Skała stanowi dla mnie ogromny zaszczyt!"

        play sound "audio/sfx/klask.mp3"

        all "brawo, brawo, brawo"

        eryk "Skała to świetny symbol przemiany jaką po 1989 roku przeszła Polska!"

        play sound "audio/sfx/klask.mp3"

        all "brawo, brawo, brawo"

        eryk "Kiedyś tu nie było nic, zero, a teraz? "
        eryk "Teraz jest tu kasyno!"

        play sound "audio/sfx/klask.mp3"

        all "brawo, brawo, brawo"

        luszcz "(Jezus maria, czuję się jak w Korei)"

        eryk "Ale wracając do tematu"
        eryk "Dziś na tym Balu, w tym symbolicznym miejscu jakim jest Skała, Polska i Japonia podpiszę nową umowę gospodarczą, która wzmocni gospodarki obydwu naszych wspaniałych krajów!"

        play sound "audio/sfx/klask.mp3"

        all "brawo, brawo, brawo"

        eryk "Dlatego teraz poprosiłbym o głos premiera Polski, Donalda Tuska!"

        show tusk neutral at right
        tusk "Dziękuję Panie Ambasadorze"

        show tusk neutral:
            xalign 0.6
            yalign 1.0
        show eryk neutral right zorder 1 at left
        show shinobu neutral right zorder 2:
            xalign 0.1
            yalign 1.0

        tusk "Guten Tag wszyscy!"
        tusk "Zebraliśmy się tutaj, aby rozpocząć całkowicie nowy rozdział w histori Polski!"

        play sound "audio/sfx/cisza.mp3"

        all "..."

        tusk "Dzięki wynegocjowanemu przezemnie dealu z Japonią, Polska zyska, dużo zyska i nic nie straci!"

        play sound "audio/sfx/cisza.mp3"

        all "..."

        tusk "Dlatego, prosze głosujcie na KO w kolejnych wyborach UwU"

        play sound "audio/sfx/cisza.mp3"

        all "..."

        tusk "Dziękuję to wszystko"

        hide tusk
        show eryk neutral right zorder 1 at center
        show shinobu neutral right zorder 2 at left

        eryk "Dziękuję bardzo za te ciepłe słowa."
        eryk "A teraz poprosiłbym prezydenta Karola Nawrockiego o zabranie głosu"

        show nawrocki neutral at right
        nawrocki "Dziękuję Panie Ambasadorze"

        show nawrocki neutral:
            xalign 0.6
            yalign 1.0
        show eryk neutral right zorder 1 at left
        show shinobu neutral right zorder 2:
            xalign 0.1
            yalign 1.0

        nawrocki "Drodzy państwo!"
        nawrocki "Tusk niszczy Polskę i wszyscy to wiemy!"
        nawrocki "I tak również było w przypadku tej umowy gospodarczej z Japonią!"

        play sound "audio/sfx/cisza.mp3"

        all "..."

        nawrocki "Tusk tak naprawdę początkowo chciał zawrzeć umowę z Niemcami!"

        play sound "audio/sfx/cisza.mp3"

        all "..."

        nawrocki "Jedynie me dzielne weto i sprawne negocjacje z Japonią pozwoliły, aby Polska zamiast ssać niemieckiego kutasa mogła ssać japońskiego!"

        play sound "audio/sfx/cisza.mp3"

        all "..."

        nawrocki "Dziękuję to wszystko"

        hide nawrocki
        show eryk neutral right zorder 1 at center
        show shinobu neutral right zorder 2 at left

        eryk "Dziękuję bardzo panie Prezydeńcie"

        eryk "Drodzy goście, wznieśmy teraz toast za nasze dwa bratnie narody i rozpocznijmy Bal!"

        nikt "Dla pana szampan?"
        
        luszcz "kurcze eeeee"

        menu:
            "{b}Tak{/b}":
                $ alko_lvl += 1
                luszcz "Tak, poproszę"

                nikt "proszę"

                luszcz "dziękuję"

                eryk "Na zdrowie!"

                all "Na zdrowie!"

                play sound "audio/sfx/toast.mp3"

                "{i}Łuszczu wypił szampan{/i}"

                eryk "Ahhh, a teraz niech rozpocznie się bal!"

            
            "{b}Tak, ale bezalkoholowy{/b}":
                luszcz "Tak, ale bezalkoholowy"

                nikt "już podaję"
                nikt "prosze"

                luszcz "dziękuję"

                eryk "Na zdrowie!"

                all "Na zdrowie!"

                play sound "audio/sfx/toast.mp3"

                "{i}Łuszczu wypił swój bezalkoholowy szampan{/i}"

                eryk "Ahhh, a teraz niech rozpocznie się bal!"

            "{b}Nie{/b}":
                luszcz "Nie dziękuję"

                eryk "Na zdrowie!"

                all "Na zdrowie!"

                play sound "audio/sfx/toast.mp3"

                "{i}Łuszczu przygląda się jak inni piją szampana{/i}"

                eryk "Ahhh, a teraz niech rozpocznie się bal!"
        
        scene bg bal4 with fade
        play music "audio/music/polonez.mp3"
        show luszcz bal at center

        "{i}Muzyka rozpoczeła grać, a ludzie zaczeli dobierać się w pary do pierwszego tańca{/i}"

        if lilith_social_link == 2 and toxic_pea_social_link >= 2 and toxic_pea_social_link < 6 and gotka_szpont == 1 and gotka_social_link < 10:
            show luszcz bal at slightleft
            show gotka neutral right at slightright

            gotka "Zatańczymy moja świnko morska?"

            show lilith neutral5 at left
            show luszcz bal right at center
            show gotka neutral right at right

            with vpunch
            lilith "Łuszczu, co to za kobieta?"

            show toxic_pea neutral at slightright
            show gotka neutral right at right
            show luszcz bal at center
            show lilith neutral5 at left

            toxic "EMMMMM WHAT THE SIGMA!!!!?"
            toxic "Co to za baby Łuszczu?"

            with vpunch
            gotka "Dokładnie, Łuszczu co to za ludzie?"

            luszcz "(awww fuck!)"

            menu:
                "{b}Co robić?{/b}"

                "{b}Graj o pełną stawkę{/b}":
                    luszcz "emmm, bo wiecie..."

                    show luszcz bal right

                    luszcz "Ja kiedyś oglądałem takie jedno animu..."

                    show luszcz bal

                    luszcz "i w tym animu był własnie taki wątek, że..."

                    show luszcz bal right

                    luszcz "chłopowi ujebało ręke i ojca, a matka stała się bardziej upośledzona niż była"

                    show luszcz bal

                    luszcz "i chłop miał załamkę"

                    show luszcz bal right

                    luszcz "i żone"

                    show luszcz bal

                    luszcz "ale żona była w domu"

                    show luszcz bal right

                    luszcz "a załamka była teraz"

                    show luszcz bal

                    luszcz "i wtedy do tego gościa przyszła jego 40 letnia mistrzyni, która ma tak naprawde 20 lat, bo jej rasa stażeje sie 2 razy wolniej nirz ludzie"

                    show luszcz bal right

                    luszcz "i ona go wyruchała na pocieszenie!"

                    show luszcz bal

                    luszcz "i on ją też wziął za żone!"

                    show luszcz bal right

                    luszcz "i od teraz miał dużą 3 osobową familje i żyli długo i szczęśliwie! KONIEC"

                    show luszcz bal

                    gotka "..."

                    show luszcz bal right

                    lilith "..."

                    show luszcz bal

                    toxic "..."

                    luszcz "To co powiecie na taki rozszerzony trójkącik?"

                    gotka "A spierdalaj z nami koniec!"

                    $ gotka_social_link = 9
                    $ gotka_wybory = 0
                    hide gotka
                    show toxic_pea neutral at right

                    luszcz "..."
                    show luszcz bal right 

                    lilith "Z nami kurwa też, idę się zajebać"

                    hide lilith
                    $ lilith_social_link = 10

                    show luszcz bal

                    toxic "z nami również"

                    play sound "audio/sfx/plucie.mp3"

                    "{i}Toxic Pea pluje Łuszczowi na twarz obślizgłą kartką{/i}"

                    toxic "spierdalaj"

                    hide toxic_pea 
                    show luszcz bal at center

                    "{i}Łuszcz zdejmuje kartkę z twarzy i zaczyna ją czytać{/i}"

                    luszcz "“Ja, Toxic Pea, oświadczam że podpisuję się pod agendę obywatela Skały Macieja Cwela Łuszcza. Jestem wdzięczny za jego usługi seksualne, w tym palcowanie czy seks analny oraz miauczenie w ich procesie. Ten papier może być użyty jako głos w dowolnym głosowaniu jaki Maciej Cwel Łuszcz sobie wymarzy.”"
                    luszcz "…"
                    luszcz "Heh, pżynajmniej chociaż tyle."
                    luszcz "Niech ja to tylko wyczyszczę"

                    "{i}*siioooooooorb*{/i}"

                    luszcz "Jest szansa rze będę tęsknić za tym smakiem."

                    $ toxic_pea_social_link = 6
                    $ toxic_pea_wybory = 2
                    $ toxic_limit = 1
                    $ timer += 15

                    if zyd_social_link > 0:
                        show luszcz bal at slightleft
                        show shinobu neutral at slightright

                        shinobu "Emmm halo"

                        luszcz "..."

                        shinobu "Widziałam, widziałam tą scene i eeee wszystko okej?"

                        luszcz "emmm"
                        luszcz "..."

                        luszcz "nieee, znaczy tak oki, dzięki pani Loli"

                        shinobu "Shinobu się nazywam"

                        luszcz "shinobu"

                        shinobu "..."

                        luszcz "..."

                        shinobu "Mój Pan Cię wzywa na spotkanie. Ma do Ciebie pewną poufną sprawę."

                        luszcz "emmm do mnie?"

                        shinobu "Też mnie to dziwi"

                        luszcz "..."

                        shinobu "..."

                        luszcz "..."
                        luszcz "zobaczę może przyjdę"

                        shinobu "mój pan będzie w strefie ViP w sali jadalnej"
                        shinobu "fajnie jakbyś przyszedł!"

                        hide shinobu
                        show luszcz bal at center

                        luszcz "ciekawe o co może chodzić"

                    if tarczownik_sojusznik == 1 and gotka_social_link < 10:
                        tarczownik "O hej Łuszczu mam sprawę!"

                        show luszcz bal at slightleft
                        show tarczownik neutral at slightright

                        luszcz "O co chodzi?"

                        tarczownik "Eeeeem załatwiłem sobię troszkę towaru..."
                        tarczownik "ale trochę boję się od kogo go dostanę i eee byłbym wdzięczny jeśli poszedłbyś ze mną..."

                        luszcz "Jakiego towaru!?!?"

                        tarczownik "A czy to ważne?"

                        luszcz "TAK!"

                        tarczownik "zobaczysz na miejscu"
                        tarczownik "To pójdziesz ze mną?"

                        luszcz "eeee zobaczę"

                        tarczownik "To jak coś czekam przy toaletach."

                        hide tarczownik
                        show luszcz bal at center

                        luszcz "WTF? mega crazy"
                    
                    luszcz "..."

                    jump bal3

                "{b}Gotka{/b}":
                    luszcz "Nie mam pojęcia mój ty wilku alfa"

                    show luszcz bal right

                    luszcz "sio, idźcie sobie, nie znam was!"

                    lilith "ahh tak się bawimy?"
                    lilith "to! to!"
                    lilith "to idę się zabić, dowidzenia"

                    hide lilith
                    $ lilith_social_link = 10

                    show luszcz bal

                    toxic "spierdalaj"

                    play sound "audio/sfx/plucie.mp3"

                    "{i}Toxic Pea pluje Łuszczowi na twarz obślizgłą kartką{/i}"

                    toxic "Nara."

                    hide toxic_pea 
                    show luszcz bal at slightleft
                    show gotka neutral right at slightright

                    "{i}Łuszcz zdejmuje kartkę z twarzy i zaczyna ją czytać{/i}"

                    luszcz "(“Ja, Toxic Pea, oświadczam że podpisuję się pod agendę obywatela Skały Macieja Cwela Łuszcza. Jestem wdzięczny za jego usługi seksualne, w tym palcowanie czy seks analny oraz miauczenie w ich procesie. Ten papier może być użyty jako głos w dowolnym głosowaniu jaki Maciej Cwel Łuszcz sobie wymarzy.”)"
                    luszcz "…"
                    luszcz "(Heh, pżynajmniej tyle)"
                    luszcz "(Niech ja to tylko wyczyszczę)"

                    "{i}*siioooooooorb*{/i}"

                    luszcz "(Jest szansa rze będę tęsknić za tym smakiem.)"

                    $ toxic_pea_social_link = 6
                    $ toxic_pea_wybory = 2
                    $ toxic_limit = 1

                    luszcz "Jezu co za wariaci"

                    gotka "..."

                    luszcz "No serio ja ich nie znam, przecież WTF co to w ogóle było!"

                    gotka "..."

                    luszcz "eee yyyyy ee TAŃCZYMY?"

                    gotka "..."
                    gotka "niech będzie"
                    gotka "ale od teraz mam cię cały czas na oku"

                    scene bg black with fade
                    "{i}Łuszczu i Gotka dołączyli się do reszty tańczących na sali{/i}"
                    "{i}Jednakże ich ruchu były wykonywane jakby od niechcenia i z odrazą{/i}"
                    "{i}Po chwili zmieniła się muzyka, a Łuszczu i Gotka jak najszybciej zeszli z parkietu{/i}"

                    scene bg bal4 with fade
                    $ timer += 15
                    show luszcz bal at slightleft
                    show gotka neutral right at slightright

                    gotka "To było...!"
                    gotka "Doprawdy żałosne, jezus maria jak można tak wszystko zjebać!"

                    luszcz "Emmm no sorki no..."

                    gotka "ehhh szkoda strzępić ryja"
                    
                    if gotka_social_link >= 1 and gotka_social_link < 10 and tarczownik_social_link >= 1 and tarczownik_social_link <= 2:
                        gotka "A właśnie Łuszczu, jest sprawa"
                        gotka "Potrzebuję, żebyś gdzieś ze mną poszedł"
                        gotka "Nie wystawisz przecież MNIE, swojej dziewczyny co nie?"

                        luszcz "emmm sorki jeszcze zobaczę mój alfa wilku"

                        gotka "Łuszczu!"

                        luszcz "No spróbuję, no raczej tak..."

                        gotka "To czekam przy toaletach"
                        gotka "Jak będziesz gotowy to przyjdź"

                        hide gotka
                        show luszcz bal at center

                        luszcz "ufff"
                    
                    else:
                        luszcz "..."

                        gotka "..."
                        gotka "To ja wracam do naszego stolika"
                        gotka "Idziesz ze mną?"

                        luszcz "emmmm, jeszcze zobaczę"

                        gotka "Dobrze to jak coś wiesz gdzie mnie szukać"

                        hide gotka
                        show luszcz bal at center

                        luszcz "..."
                    
                    if zyd_social_link > 0:
                        show luszcz bal at slightleft
                        show shinobu neutral at slightright

                        shinobu "O tu jesteś!"
                        shinobu "Widziałam twój taniec i eeeee widać po tobie"

                        luszcz "..?"

                        luszcz "Co po mnie widać pani Loli?"

                        shinobu "Aggghhhh, SHI-NO-BU, Shinobu się nazywam"

                        luszcz "shinobu"

                        shinobu "bardzo ładnie"

                        luszcz "..."

                        shinobu "..."

                        shinobu "Mój Pan Cię wzywa na spotkanie. Ma do Ciebie pewną poufną sprawę."

                        luszcz "emmm do mnie?"

                        shinobu "Też mnie dziwi, że mój pan chce się zadawać z kimś takim jak ty"

                        luszcz "niemiłe"

                        shinobu "niemiłe, ale prawdziwe"

                        luszcz "..."
                        luszcz "zobaczę może przyjdę"

                        shinobu "mój pan będzie w strefie ViP w sali jadalnej"
                        shinobu "lepiej żebyś przyszedł!"

                        hide shinobu
                        show luszcz bal at center

                        luszcz "ehhh, ciekawe o co może chodzić"

                    if tarczownik_sojusznik == 1 and gotka_social_link < 10:
                        tarczownik "O hej Łuszczu mam sprawę!"

                        show luszcz bal at slightleft
                        show tarczownik neutral at slightright

                        luszcz "O co chodzi?"

                        tarczownik "Eeeeem załatwiłem sobię troszkę towaru..."
                        tarczownik "ale trochę boję się od kogo go dostanę i eee byłbym wdzięczny jeśli poszedłbyś ze mną..."

                        luszcz "Jakiego towaru!?!?"

                        tarczownik "A czy to ważne?"

                        luszcz "TAK!"

                        tarczownik "zobaczysz na miejscu"
                        tarczownik "To pójdziesz ze mną?"

                        luszcz "eeee zobaczę"

                        tarczownik "To jak coś czekam przy toaletach."

                        hide tarczownik
                        show luszcz bal at center

                        luszcz "WTF? mega crazy"
                    
                    luszcz "..."

                    jump bal3

                "{b}Lilith{/b}":
                    show luszcz bal right

                    luszcz "Nie wiem kim są ci ludzie!"

                    show luszcz bal

                    luszcz "Coś wy za jedni!?"
                    luszcz "Sio odemnie, bo, bo"
                    luszcz "sio"

                    gotka "..!?"
                    gotka "Czyli tak się bawimy!!!?"
                    gotka "To wiesz co!?"

                    luszcz "jajco boom (przepraszam pani gotko...)"

                    gotka "..!"
                    gotka "spierdalaj!"

                    $ gotka_social_link = 9
                    $ gotka_wybory = 0

                    hide gotka
                    show toxic_pea neutral at right
                    toxic "dokładnie tak"
                    toxic "spierdalaj"

                    play sound "audio/sfx/plucie.mp3"

                    "{i}Toxic Pea pluje Łuszczowi na twarz obślizgłą kartką{/i}"

                    toxic "Nara."

                    hide toxic_pea 
                    show luszcz bal right at slightright
                    show lilith neutral5 at slightleft

                    "{i}Łuszcz zdejmuje kartkę z twarzy i zaczyna ją czytać{/i}"

                    luszcz "(“Ja, Toxic Pea, oświadczam że podpisuję się pod agendę obywatela Skały Macieja Cwela Łuszcza. Jestem wdzięczny za jego usługi seksualne, w tym palcowanie czy seks analny oraz miauczenie w ich procesie. Ten papier może być użyty jako głos w dowolnym głosowaniu jaki Maciej Cwel Łuszcz sobie wymarzy.”)"
                    luszcz "…"
                    luszcz "(Heh, pżynajmniej tyle)"
                    luszcz "(Niech ja to tylko wyczyszczę)"

                    "{i}*siioooooooorb*{/i}"

                    luszcz "(Jest szansa rze będę tęsknić za tym smakiem.)"

                    $ toxic_pea_social_link = 6
                    $ toxic_pea_wybory = 2
                    $ toxic_limit = 1

                    show luszcz bal right 
                    luszcz "Jezu co za wariaty"

                    lilith "..."

                    luszcz "No serio ich nie znam, przecież WTF co to są za ludzie!"

                    lilith "..."

                    luszcz "To eee... tańczymy Lilith?"

                    lilith "zatańczmy"

                    scene bg black with fade
                    "{i}Łuszczu i Lilith dołączyli się do reszty tańczących na sali{/i}"
                    "{i}Jednakże ich ruchu były wykonywane jakby od niechcenia i z odrazą{/i}"
                    "{i}Po chwili zmieniła się muzyka, a Łuszczu i Lilith jak najszybciej zeszli z parkietu{/i}"

                    scene bg bal4 with fade
                    $ timer += 15

                    show luszcz bal at slightleft
                    show lilith neutral2 right at slightright

                    lilith "To było...!"
                    lilith "Tak jakby okej"

                    luszcz "Emmm no sorki no nie umiem tanczyć"

                    lilith "emm nie no jest okej"
                    
                    luszcz "..."

                    lilith "..."
                    lilith "To ja wracam do naszego stolika"
                    lilith "Idziesz ze mną?"

                    luszcz "emmmm, jeszcze zobaczę"

                    lilith "Dobrze to jak coś wiesz gdzie mnie szukać"

                    hide lilith
                    show luszcz bal at center

                    luszcz "..."
                
                    if zyd_social_link > 0:
                        show luszcz bal at slightleft
                        show shinobu neutral at slightright

                        shinobu "O tu jesteś!"
                        shinobu "Widziałam twój taniec i eeeee widać po tobie"

                        luszcz "..?"

                        luszcz "Co po mnie widać pani Loli?"

                        shinobu "Aggghhhh, SHI-NO-BU, Shinobu się nazywam"

                        luszcz "shinobu"

                        shinobu "bardzo ładnie"

                        luszcz "..."

                        shinobu "..."

                        shinobu "Mój Pan Cię wzywa na spotkanie. Ma do Ciebie pewną poufną sprawę."

                        luszcz "emmm do mnie?"

                        shinobu "Też mnie dziwi, że mój pan chce się zadawać z kimś takim jak ty"

                        luszcz "niemiłe"

                        shinobu "niemiłe, ale prawdziwe"

                        luszcz "..."
                        luszcz "zobaczę może przyjdę"

                        shinobu "mój pan będzie w strefie ViP w sali jadalnej"
                        shinobu "lepiej żebyś przyszedł!"

                        hide shinobu
                        show luszcz bal at center

                        luszcz "ehhh, ciekawe o co może chodzić"

                    if tarczownik_sojusznik == 1 and gotka_social_link < 10:
                        tarczownik "O hej Łuszczu mam sprawę!"

                        show luszcz bal at slightleft
                        show tarczownik neutral at slightright

                        luszcz "O co chodzi?"

                        tarczownik "Eeeeem załatwiłem sobię troszkę towaru..."
                        tarczownik "ale trochę boję się od kogo go dostanę i eee byłbym wdzięczny jeśli poszedłbyś ze mną..."

                        luszcz "Jakiego towaru!?!?"

                        tarczownik "A czy to ważne?"

                        luszcz "TAK!"

                        tarczownik "zobaczysz na miejscu"
                        tarczownik "To pójdziesz ze mną?"

                        luszcz "eeee zobaczę"

                        tarczownik "To jak coś czekam przy toaletach."

                        hide tarczownik
                        show luszcz bal at center

                        luszcz "WTF? mega crazy"
                    
                    luszcz "..."

                    jump bal3

                "{b}Toxic Pea{/b}":
                    show luszcz bal

                    luszcz "Nie wiem kim są te kobiety!"

                    show luszcz bal right

                    luszcz "Coś wy za jedne!?"

                    show luszcz bal

                    luszcz "Sio odemnie, bo mi chłopaka straszycie"

                    show luszcz bal right

                    luszcz "akysz"

                    show luszcz bal

                    gotka "..!?"
                    gotka "Czyli tak się bawimy!!!?"
                    gotka "To wiesz co!?"

                    luszcz "jajco boom (przepraszam pani gotko...)"

                    gotka "..!"
                    gotka "spierdalaj!"

                    $ gotka_social_link = 9
                    $ gotka_wybory = 0

                    hide gotka
                    show toxic_pea neutral at right
                    show luszcz bal right

                    lilith "..!?"
                    lilith "ah, czyli to tak..."
                    lilith "Co za wstyd na całą rodzinę"
                    lilith "Tylko moja śmierć jest w stanie zmazać tą hańbe."

                    $ lilith_social_link = 10

                    hide lilith
                    show luszcz bal at slightleft
                    show toxic_pea neutral at slightright

                    toxic "..."

                    luszcz "To eee... tańczymy tatusiu?"

                    toxic "..."
                    toxic "tańczymy..."

                    scene bg black with fade
                    "{i}Łuszczu i Toxic Pea dołączyli się do reszty tańczących na sali{/i}"
                    "{i}Jednakże ich ruchu były wykonywane jakby od niechcenia i z odrazą{/i}"
                    "{i}Po chwili zmieniła się muzyka, a Łuszczu i Toxic Pea jak najszybciej zeszli z parkietu{/i}"

                    scene bg bal4 with fade
                    $ timer += 15

                    show luszcz bal at slightleft
                    show toxic_pea neutral at slightright

                    toxic "To było...!"
                    toxic "Doprawdy żałosne, jezus maria jak można tak wszystko zjebać!"

                    luszcz "Emmm no sorki no..."

                    toxic "ehhh szkoda strzępić ryja"
                    
                    luszcz "..."

                    toxic "..."
                    toxic "To ja wracam do naszego stolika"
                    toxic "Idziesz ze mną?"

                    luszcz "emmmm, jeszcze zobaczę"

                    toxic "Dobrze to jak coś wiesz gdzie mnie szukać"

                    hide toxic_pea
                    show luszcz bal at center

                    luszcz "..."
                    
                    if zyd_social_link > 0:
                        show luszcz bal at slightleft
                        show shinobu neutral at slightright

                        shinobu "O tu jesteś!"
                        shinobu "Widziałam twój taniec i eeeee widać po tobie"

                        luszcz "..?"

                        luszcz "Co po mnie widać pani Loli?"

                        shinobu "Aggghhhh, SHI-NO-BU, Shinobu się nazywam"

                        luszcz "shinobu"

                        shinobu "bardzo ładnie"

                        luszcz "..."

                        shinobu "..."

                        shinobu "Mój Pan Cię wzywa na spotkanie. Ma do Ciebie pewną poufną sprawę."

                        luszcz "emmm do mnie?"

                        shinobu "Też mnie dziwi, że mój pan chce się zadawać z kimś takim jak ty"

                        luszcz "niemiłe"

                        shinobu "niemiłe, ale prawdziwe"

                        luszcz "..."
                        luszcz "zobaczę może przyjdę"

                        shinobu "mój pan będzie w strefie ViP w sali jadalnej"
                        shinobu "lepiej żebyś przyszedł!"

                        hide shinobu
                        show luszcz bal at center

                        luszcz "ehhh, ciekawe o co może chodzić"

                    if tarczownik_sojusznik == 1 and gotka_social_link < 10:
                        tarczownik "O hej Łuszczu mam sprawę!"

                        show luszcz bal at slightleft
                        show tarczownik neutral at slightright

                        luszcz "O co chodzi?"

                        tarczownik "Eeeeem załatwiłem sobię troszkę towaru..."
                        tarczownik "ale trochę boję się od kogo go dostanę i eee byłbym wdzięczny jeśli poszedłbyś ze mną..."

                        luszcz "Jakiego towaru!?!?"

                        tarczownik "A czy to ważne?"

                        luszcz "TAK!"

                        tarczownik "zobaczysz na miejscu"
                        tarczownik "To pójdziesz ze mną?"

                        luszcz "eeee zobaczę"

                        tarczownik "To jak coś czekam przy toaletach."

                        hide tarczownik
                        show luszcz bal at center

                        luszcz "WTF? mega crazy"
                    
                    luszcz "..."

                    jump bal3

        else:
            if lilith_social_link == 2 and toxic_pea_social_link >= 2 and toxic_pea_social_link < 6:
                show luszcz bal at slightleft
                show lilith neutral3 right at slightright

                lilith "Zatańczymy mój kochany?"

                show toxic_pea neutral right at left
                show luszcz bal right at center
                show lilith neutral2 right at right

                toxic "EMMMMM WHAT THE SIGMA!!!!?"
                toxic "Co to za baba Łuszczu?"

                show luszcz bal at center
                show lilith neutral5 right
                with vpunch
                lilith "Co to za nie miły facet Łuszczu!!?!?"

                luszcz "(oj joj)"

                menu:
                    "{b}Co robić?{/b}"

                    "{b}Graj o pełną stawkę{/b}":
                        luszcz "emmm, bo wiecie..."

                        show luszcz bal right

                        luszcz "Ja kiedyś oglądałem takie jedno animu..."

                        show luszcz bal

                        luszcz "i w tym animu był własnie taki wątek, że..."

                        show luszcz bal right

                        luszcz "chłopowi ujebało ręke i ojca, a matka stała się bardziej upośledzona niż była"

                        show luszcz bal

                        luszcz "i chłop miał załamkę"

                        show luszcz bal right

                        luszcz "i żone"

                        show luszcz bal

                        luszcz "ale żona była w domu"

                        show luszcz bal right

                        luszcz "a załamka była teraz"

                        show luszcz bal

                        luszcz "i wtedy do tego gościa przyszła jego 40 letnia mistrzyni, która ma tak naprawde 20 lat, bo jej rasa stażeje sie 2 razy wolniej nirz ludzie"

                        show luszcz bal right

                        luszcz "i ona go wyruchała na pocieszenie!"

                        show luszcz bal

                        luszcz "i on ją też wziął za żone!"

                        show luszcz bal right

                        luszcz "i od teraz miał dużą 3 osobową familje i żyli długo i szczęśliwie! KONIEC"

                        show luszcz bal

                        lilith "..."

                        show luszcz bal right

                        toxic "..."

                        show luszcz bal

                        luszcz "To co powiecie na trójkącik?"

                        lilith "Aaa aaa"
                        lilith "A idę się zajebać"

                        $ lilith_social_link = 10
                        hide lilith

                        luszcz "..."
                        show luszcz bal right 

                        toxic "NIE"

                        play sound "audio/sfx/plucie.mp3"

                        "{i}Toxic Pea pluje Łuszczowi na twarz obślizgłą kartką{/i}"

                        toxic "spierdalaj"

                        hide toxic_pea 
                        show luszcz bal right at center

                        "{i}Łuszcz zdejmuje kartkę z twarzy i zaczyna ją czytać{/i}"

                        luszcz "“Ja, Toxic Pea, oświadczam że podpisuję się pod agendę obywatela Skały Macieja Cwela Łuszcza. Jestem wdzięczny za jego usługi seksualne, w tym palcowanie czy seks analny oraz miauczenie w ich procesie. Ten papier może być użyty jako głos w dowolnym głosowaniu jaki Maciej Cwel Łuszcz sobie wymarzy.”"
                        luszcz "…"
                        luszcz "Heh, pżynajmniej chociaż tyle."
                        luszcz "Niech ja to tylko wyczyszczę"

                        "{i}*siioooooooorb*{/i}"

                        luszcz "Jest szansa rze będę tęsknić za tym smakiem."

                        $ toxic_pea_social_link = 6
                        $ toxic_pea_wybory = 2
                        $ toxic_limit = 1
                        $ timer += 15

                        luszcz "..."

                        if zyd_social_link > 0:
                            show luszcz bal at slightleft
                            show shinobu neutral at slightright

                            shinobu "Emmm halo"

                            luszcz "..."

                            shinobu "Widziałam, widziałam tą scene i eeee wszystko okej?"

                            luszcz "emmm"
                            luszcz "..."

                            luszcz "nieee, znaczy tak oki, dzięki pani Loli"

                            shinobu "Shinobu się nazywam"

                            luszcz "shinobu"

                            shinobu "..."

                            luszcz "..."

                            shinobu "Mój Pan Cię wzywa na spotkanie. Ma do Ciebie pewną poufną sprawę."

                            luszcz "emmm do mnie?"

                            shinobu "Też mnie to dziwi"

                            luszcz "..."

                            shinobu "..."

                            luszcz "..."
                            luszcz "zobaczę może przyjdę"

                            shinobu "mój pan będzie w strefie ViP w sali jadalnej"
                            shinobu "fajnie jakbyś przyszedł!"

                            hide shinobu
                            show luszcz bal at center

                            luszcz "ciekawe o co może chodzić"

                        if gotka_social_link >= 1 and gotka_social_link < 10 and tarczownik_social_link >= 1 and tarczownik_social_link <= 2:
                            gotka "Ej Łuszczu!"
                            
                            show luszcz bal at slightleft
                            show gotka neutral right at slightright

                            gotka "Masz dla mnie chwilkę?"

                            luszcz "Ja!?"

                            gotka "Tak, ty!"
                            gotka "Potrzebuję, żebyś gdzieś ze mną poszedł"

                            luszcz "emmm zobaczę mamo, bo mam coś innego jeszcze do zrobienia"

                            gotka "Dobrze, będę czekała przy toaletach"

                            hide gotka
                            show luszcz bal at center

                            luszcz "crazy timing!"

                        if tarczownik_sojusznik == 1 and gotka_social_link < 10:
                            tarczownik "O hej Łuszczu mam sprawę!"

                            show luszcz bal at slightleft
                            show tarczownik neutral at slightright

                            luszcz "O co chodzi?"

                            tarczownik "Eeeeem załatwiłem sobię troszkę towaru..."
                            tarczownik "ale trochę boję się od kogo go dostanę i eee byłbym wdzięczny jeśli poszedłbyś ze mną..."

                            luszcz "Jakiego towaru!?!?"

                            tarczownik "A czy to ważne?"

                            luszcz "TAK!"

                            tarczownik "zobaczysz na miejscu"
                            tarczownik "To pójdziesz ze mną?"

                            luszcz "eeee zobaczę"

                            tarczownik "To jak coś czekam przy toaletach."

                            hide tarczownik
                            show luszcz bal at center

                            luszcz "WTF? mega crazy"
                        
                        luszcz "..."

                        jump bal3

                    "{b}Lilith{/b}":
                        luszcz "Nie mam pojęcia moja kochana"

                        show luszcz bal right

                        luszcz "sio, akysz ty, ty głupi clankerze"

                        toxic "ahh tak się bawimy?"

                        play sound "audio/sfx/plucie.mp3"

                        "{i}Toxic Pea pluje Łuszczowi na twarz obślizgłą kartką{/i}"

                        toxic "Nara."

                        hide toxic_pea 
                        show luszcz bal at slightleft
                        show lilith neutral5 right at slightright

                        "{i}Łuszcz zdejmuje kartkę z twarzy i zaczyna ją czytać{/i}"

                        luszcz "(“Ja, Toxic Pea, oświadczam że podpisuję się pod agendę obywatela Skały Macieja Cwela Łuszcza. Jestem wdzięczny za jego usługi seksualne, w tym palcowanie czy seks analny oraz miauczenie w ich procesie. Ten papier może być użyty jako głos w dowolnym głosowaniu jaki Maciej Cwel Łuszcz sobie wymarzy.”)"
                        luszcz "…"
                        luszcz "(Heh, pżynajmniej tyle)"
                        luszcz "(Niech ja to tylko wyczyszczę)"

                        "{i}*siioooooooorb*{/i}"

                        luszcz "(Jest szansa rze będę tęsknić za tym smakiem.)"

                        $ toxic_pea_social_link = 6
                        $ toxic_pea_wybory = 2
                        $ toxic_limit = 1

                        show luszcz bal 
                        luszcz "Jezu co za wariat"

                        lilith "..."

                        luszcz "No serio go nie znam, przecież WTF co za człwowiek z niego!"

                        lilith "..."

                        luszcz "To eee... tańczymy Lilith?"

                        lilith "..."

                        show lilith neutral3 right

                        lilith "zatańczmy"

                        scene bg black with fade
                        "{i}Łuszczu i Lilith dołączyli się do reszty tańczących na sali{/i}"
                        "{i}Jednakże ich ruchu były wykonywane jakby od niechcenia i z odrazą{/i}"
                        "{i}Po chwili zmieniła się muzyka, a Łuszczu i Lilith jak najszybciej zeszli z parkietu{/i}"

                        scene bg bal4 with fade
                        $ timer += 15

                        show luszcz bal at slightleft
                        show lilith neutral2 right at slightright

                        lilith "To było...!"
                        lilith "Tak jakby okej"

                        luszcz "Emmm no sorki no nie umiem tanczyć"

                        lilith "emm nie no jest okej"
                        
                        luszcz "..."

                        lilith "..."
                        lilith "To ja wracam do naszego stolika"
                        lilith "Idziesz ze mną?"

                        luszcz "emmmm, jeszcze zobaczę"

                        lilith "Dobrze to jak coś wiesz gdzie mnie szukać"

                        hide lilith
                        show luszcz bal at center

                        luszcz "..."
                        
                        if zyd_social_link > 0:
                            show luszcz bal at slightleft
                            show shinobu neutral at slightright

                            shinobu "O tu jesteś!"
                            shinobu "Widziałam twój taniec i eeeee widać po tobie"

                            luszcz "..?"

                            luszcz "Co po mnie widać pani Loli?"

                            shinobu "Aggghhhh, SHI-NO-BU, Shinobu się nazywam"

                            luszcz "shinobu"

                            shinobu "bardzo ładnie"

                            luszcz "..."

                            shinobu "..."

                            shinobu "Mój Pan Cię wzywa na spotkanie. Ma do Ciebie pewną poufną sprawę."

                            luszcz "emmm do mnie?"

                            shinobu "Też mnie dziwi, że mój pan chce się zadawać z kimś takim jak ty"

                            luszcz "niemiłe"

                            shinobu "niemiłe, ale prawdziwe"

                            luszcz "..."
                            luszcz "zobaczę może przyjdę"

                            shinobu "mój pan będzie w strefie ViP w sali jadalnej"
                            shinobu "lepiej żebyś przyszedł!"

                            hide shinobu
                            show luszcz bal at center

                            luszcz "ehhh, ciekawe o co może chodzić"

                        if gotka_social_link >= 1 and gotka_social_link < 10 and tarczownik_social_link >= 1 and tarczownik_social_link <= 2:
                            gotka "Ej Łuszczu!"
                            
                            show luszcz bal at slightleft
                            show gotka neutral right at slightright

                            gotka "Masz dla mnie chwilkę?"

                            luszcz "Ja!?"

                            gotka "Tak, ty!"
                            gotka "Potrzebuję, żebyś gdzieś ze mną poszedł"

                            luszcz "emmm zobaczę mamo, bo mam coś innego jeszcze do zrobienia"

                            gotka "Dobrze, będę czekała przy toaletach"

                            hide gotka
                            show luszcz bal at center

                            luszcz "crazy!"

                        if tarczownik_sojusznik == 1 and gotka_social_link < 10:
                            tarczownik "O hej Łuszczu mam sprawę!"

                            show luszcz bal at slightleft
                            show tarczownik neutral at slightright

                            luszcz "O co chodzi?"

                            tarczownik "Eeeeem załatwiłem sobię troszkę towaru..."
                            tarczownik "ale trochę boję się od kogo go dostanę i eee byłbym wdzięczny jeśli poszedłbyś ze mną..."

                            luszcz "Jakiego towaru!?!?"

                            tarczownik "A czy to ważne?"

                            luszcz "TAK!"

                            tarczownik "zobaczysz na miejscu"
                            tarczownik "To pójdziesz ze mną?"

                            luszcz "eeee zobaczę"

                            tarczownik "To jak coś czekam przy toaletach."

                            hide tarczownik
                            show luszcz bal at center

                            luszcz "WTF? mega crazy"
                        
                        luszcz "..."

                        jump bal3

                    "{b}Toxic Pea{/b}":
                        show luszcz bal right

                        luszcz "Nie wiem kim jest ta kobieta!"

                        show luszcz bal

                        luszcz "Coś ty za jedna!?"
                        luszcz "Sio odemnie, bo mi chłopaka straszysz"
                        luszcz "akysz"

                        lilith "..!?"
                        lilith "ah, czyli to tak..."
                        lilith "Co za wstyd na całą rodzinę"
                        lilith "Tylko moja śmierć jest w stanie zmazać tą hańbe."

                        $ lilith_social_link = 10

                        hide lilith
                        hide toxic_pea 
                        show luszcz bal right at slightright
                        show toxic_pea neutral right at slightleft

                        luszcz "..!?"

                        toxic "..."

                        show luszcz bal right at slightright

                        luszcz "To eee... tańczymy tatusiu?"

                        toxic "..."
                        toxic "tańczymy..."

                        scene bg black with fade
                        "{i}Łuszczu i Toxic Pea dołączyli się do reszty tańczących na sali{/i}"
                        "{i}Jednakże ich ruchu były wykonywane jakby od niechcenia i z odrazą{/i}"
                        "{i}Po chwili zmieniła się muzyka, a Łuszczu i Toxic Pea jak najszybciej zeszli z parkietu{/i}"

                        scene bg bal4 with fade
                        $ timer += 15

                        show luszcz bal at slightleft
                        show toxic_pea neutral at slightright

                        toxic "To było...!"
                        toxic "Doprawdy żałosne, jezus maria jak można tak wszystko zjebać!"

                        luszcz "Emmm no sorki no..."

                        toxic "ehhh szkoda strzępić ryja"
                        
                        luszcz "..."

                        toxic "..."
                        toxic "To ja wracam do naszego stolika"
                        toxic "Idziesz ze mną?"

                        luszcz "emmmm, jeszcze zobaczę"

                        toxic "Dobrze to jak coś wiesz gdzie mnie szukać"

                        hide toxic_pea
                        show luszcz bal at center

                        luszcz "..."
                        
                        if zyd_social_link > 0:
                            show luszcz bal at slightleft
                            show shinobu neutral at slightright

                            shinobu "O tu jesteś!"
                            shinobu "Widziałam twój taniec i eeeee widać po tobie"

                            luszcz "..?"

                            luszcz "Co po mnie widać pani Loli?"

                            shinobu "Aggghhhh, SHI-NO-BU, Shinobu się nazywam"

                            luszcz "shinobu"

                            shinobu "bardzo ładnie"

                            luszcz "..."

                            shinobu "..."

                            shinobu "Mój Pan Cię wzywa na spotkanie. Ma do Ciebie pewną poufną sprawę."

                            luszcz "emmm do mnie?"

                            shinobu "Też mnie dziwi, że mój pan chce się zadawać z kimś takim jak ty"

                            luszcz "niemiłe"

                            shinobu "niemiłe, ale prawdziwe"

                            luszcz "..."
                            luszcz "zobaczę może przyjdę"

                            shinobu "mój pan będzie w strefie ViP w sali jadalnej"
                            shinobu "lepiej żebyś przyszedł!"

                            hide shinobu
                            show luszcz bal at center

                            luszcz "ehhh, ciekawe o co może chodzić"

                        if gotka_social_link >= 1 and gotka_social_link < 10 and tarczownik_social_link >= 1 and tarczownik_social_link <= 2:
                            gotka "Ej Łuszczu!"
                            
                            show luszcz bal at slightleft
                            show gotka neutral right at slightright

                            gotka "Masz dla mnie chwilkę?"

                            luszcz "Ja!?"

                            gotka "Tak, ty!"
                            gotka "Potrzebuję, żebyś gdzieś ze mną poszedł"

                            luszcz "emmm zobaczę mamo, bo mam coś innego jeszcze do zrobienia"

                            gotka "Dobrze, będę czekała przy toaletach"

                            hide gotka
                            show luszcz bal at center

                            luszcz "crazy!"

                        if tarczownik_sojusznik == 1 and gotka_social_link < 10:
                            tarczownik "O hej Łuszczu mam sprawę!"

                            show luszcz bal at slightleft
                            show tarczownik neutral at slightright

                            luszcz "O co chodzi?"

                            tarczownik "Eeeeem załatwiłem sobię troszkę towaru..."
                            tarczownik "ale trochę boję się od kogo go dostanę i eee byłbym wdzięczny jeśli poszedłbyś ze mną..."

                            luszcz "Jakiego towaru!?!?"

                            tarczownik "A czy to ważne?"

                            luszcz "TAK!"

                            tarczownik "zobaczysz na miejscu"
                            tarczownik "To pójdziesz ze mną?"

                            luszcz "eeee zobaczę"

                            tarczownik "To jak coś czekam przy toaletach."

                            hide tarczownik
                            show luszcz bal at center

                            luszcz "WTF? mega crazy"
                        
                        luszcz "..."

                        jump bal3

            else:
                if lilith_social_link == 2 and gotka_szpont == 1 and gotka_social_link < 10:
                    show luszcz bal at slightleft
                    show gotka neutral right at slightright

                    gotka "Zatańczymy moja świnko morska?"

                    show lilith neutral5 at left
                    show luszcz bal right at center
                    show gotka neutral right at right

                    with vpunch
                    toxic "Łuszczu, co to za kobieta?"

                    show luszcz bal at center
                    with vpunch
                    gotka "Dokładnie, Łuszczu co to za kobieta?"

                    luszcz "(oj joj)"

                    menu:
                        "{b}Co robić?{/b}"

                        "{b}Graj o pełną stawkę{/b}":
                            luszcz "emmm, bo wiecie..."

                            show luszcz bal right

                            luszcz "Ja kiedyś oglądałem takie jedno animu..."

                            show luszcz bal

                            luszcz "i w tym animu był własnie taki wątek, że..."

                            show luszcz bal right

                            luszcz "chłopowi ujebało ręke i ojca, a matka stała się bardziej upośledzona niż była"

                            show luszcz bal

                            luszcz "i chłop miał załamkę"

                            show luszcz bal right

                            luszcz "i żone"

                            show luszcz bal

                            luszcz "ale żona była w domu"

                            show luszcz bal right

                            luszcz "a załamka była teraz"

                            show luszcz bal

                            luszcz "i wtedy do tego gościa przyszła jego 40 letnia mistrzyni, która ma tak naprawde 20 lat, bo jej rasa stażeje sie 2 razy wolniej nirz ludzie"

                            show luszcz bal right

                            luszcz "i ona go wyruchała na pocieszenie!"

                            show luszcz bal

                            luszcz "i on ją też wziął za żone!"

                            show luszcz bal right

                            luszcz "i od teraz miał dużą 3 osobową familje i żyli długo i szczęśliwie! KONIEC"

                            show luszcz bal

                            gotka "..."

                            show luszcz bal right

                            lilith "..."

                            show luszcz bal

                            luszcz "To co powiecie na trójkącik?"

                            gotka "A spierdalaj z nami koniec!"

                            $ gotka_social_link = 9
                            $ gotka_wybory = 0
                            hide gotka

                            luszcz "..."
                            show luszcz bal right 

                            lilith "Z nami kurwa też, idę się zajebać"

                            hide lilith
                            $ lilith_social_link = 10
                            show luszcz bal right at center

                            luszcz "..."
                            luszcz "emmm, plan troszkę nie wypalił"

                            $ timer += 15

                            if zyd_social_link > 0:
                                show luszcz bal at slightleft
                                show shinobu neutral at slightright

                                shinobu "Emmm halo"

                                luszcz "..."

                                shinobu "Widziałam, widziałam tą scene i eeee wszystko okej?"

                                luszcz "emmm"
                                luszcz "..."

                                luszcz "nieee, znaczy tak oki, dzięki pani Loli"

                                shinobu "Shinobu się nazywam"

                                luszcz "shinobu"

                                shinobu "..."

                                luszcz "..."

                                shinobu "Mój Pan Cię wzywa na spotkanie. Ma do Ciebie pewną poufną sprawę."

                                luszcz "emmm do mnie?"

                                shinobu "Też mnie to dziwi"

                                luszcz "..."

                                shinobu "..."

                                luszcz "..."
                                luszcz "zobaczę może przyjdę"

                                shinobu "mój pan będzie w strefie ViP w sali jadalnej"
                                shinobu "fajnie jakbyś przyszedł!"

                                hide shinobu
                                show luszcz bal at center

                                luszcz "ciekawe o co może chodzić"

                            if tarczownik_sojusznik == 1 and gotka_social_link < 10:
                                tarczownik "O hej Łuszczu mam sprawę!"

                                show luszcz bal at slightleft
                                show tarczownik neutral at slightright

                                luszcz "O co chodzi?"

                                tarczownik "Eeeeem załatwiłem sobię troszkę towaru..."
                                tarczownik "ale trochę boję się od kogo go dostanę i eee byłbym wdzięczny jeśli poszedłbyś ze mną..."

                                luszcz "Jakiego towaru!?!?"

                                tarczownik "A czy to ważne?"

                                luszcz "TAK!"

                                tarczownik "zobaczysz na miejscu"
                                tarczownik "To pójdziesz ze mną?"

                                luszcz "eeee zobaczę"

                                tarczownik "To jak coś czekam przy toaletach."

                                hide tarczownik
                                show luszcz bal at center

                                luszcz "WTF? mega crazy"
                            
                            luszcz "..."

                            jump bal3

                        "{b}Gotka{/b}":
                            luszcz "Nie mam pojęcia mój ty wilku alfa"

                            show luszcz bal right

                            luszcz "sio, idź sobie, nie znam Cię!"

                            lilith "ahh tak się bawimy?"
                            lilith "to! to!"
                            lilith "to idę się zabić, dowidzenia"

                            hide lilith
                            $ lilith_social_link = 10
                            show luszcz bal at slightleft
                            show gotka neutral right at slightright

                            show luszcz bal 
                            luszcz "Jezu co za wariatka"

                            gotka "..."

                            luszcz "No serio jej nie znam, przecież WTF co to w ogóle było!"

                            gotka "..."

                            luszcz "eee yyyyy ee TAŃCZYMY?"

                            gotka "..."
                            gotka "niech będzie"
                            gotka "ale od teraz mam cię cały czas na oku"

                            scene bg black with fade
                            "{i}Łuszczu i Gotka dołączyli się do reszty tańczących na sali{/i}"
                            "{i}Jednakże ich ruchu były wykonywane jakby od niechcenia i z odrazą{/i}"
                            "{i}Po chwili zmieniła się muzyka, a Łuszczu i Gotka jak najszybciej zeszli z parkietu{/i}"

                            scene bg bal4 with fade
                            $ timer += 15
                            show luszcz bal at slightleft
                            show gotka neutral right at slightright

                            gotka "To było...!"
                            gotka "Doprawdy żałosne, jezus maria jak można tak wszystko zjebać!"

                            luszcz "Emmm no sorki no..."

                            gotka "ehhh szkoda strzępić ryja"
                            
                            if gotka_social_link >= 1 and gotka_social_link < 10 and tarczownik_social_link >= 1 and tarczownik_social_link <= 2:
                                gotka "A właśnie Łuszczu, jest sprawa"
                                gotka "Potrzebuję, żebyś gdzieś ze mną poszedł"
                                gotka "Nie wystawisz przecież MNIE, swojej dziewczyny co nie?"

                                luszcz "emmm sorki jeszcze zobaczę mój alfa wilku"

                                gotka "Łuszczu!"

                                luszcz "No spróbuję, no raczej tak..."

                                gotka "To czekam przy toaletach"
                                gotka "Jak będziesz gotowy to przyjdź"

                                hide gotka
                                show luszcz bal at center

                                luszcz "ufff"
                            
                            else:
                                luszcz "..."

                                gotka "..."
                                gotka "To ja wracam do naszego stolika"
                                gotka "Idziesz ze mną?"

                                luszcz "emmmm, jeszcze zobaczę"

                                gotka "Dobrze to jak coś wiesz gdzie mnie szukać"

                                hide gotka
                                show luszcz bal at center

                                luszcz "..."
                            
                            if zyd_social_link > 0:
                                show luszcz bal at slightleft
                                show shinobu neutral at slightright

                                shinobu "O tu jesteś!"
                                shinobu "Widziałam twój taniec i eeeee widać po tobie"

                                luszcz "..?"

                                luszcz "Co po mnie widać pani Loli?"

                                shinobu "Aggghhhh, SHI-NO-BU, Shinobu się nazywam"

                                luszcz "shinobu"

                                shinobu "bardzo ładnie"

                                luszcz "..."

                                shinobu "..."

                                shinobu "Mój Pan Cię wzywa na spotkanie. Ma do Ciebie pewną poufną sprawę."

                                luszcz "emmm do mnie?"

                                shinobu "Też mnie dziwi, że mój pan chce się zadawać z kimś takim jak ty"

                                luszcz "niemiłe"

                                shinobu "niemiłe, ale prawdziwe"

                                luszcz "..."
                                luszcz "zobaczę może przyjdę"

                                shinobu "mój pan będzie w strefie ViP w sali jadalnej"
                                shinobu "lepiej żebyś przyszedł!"

                                hide shinobu
                                show luszcz bal at center

                                luszcz "ehhh, ciekawe o co może chodzić"

                            if tarczownik_sojusznik == 1 and gotka_social_link < 10:
                                tarczownik "O hej Łuszczu mam sprawę!"

                                show luszcz bal at slightleft
                                show tarczownik neutral at slightright

                                luszcz "O co chodzi?"

                                tarczownik "Eeeeem załatwiłem sobię troszkę towaru..."
                                tarczownik "ale trochę boję się od kogo go dostanę i eee byłbym wdzięczny jeśli poszedłbyś ze mną..."

                                luszcz "Jakiego towaru!?!?"

                                tarczownik "A czy to ważne?"

                                luszcz "TAK!"

                                tarczownik "zobaczysz na miejscu"
                                tarczownik "To pójdziesz ze mną?"

                                luszcz "eeee zobaczę"

                                tarczownik "To jak coś czekam przy toaletach."

                                hide tarczownik
                                show luszcz bal at center

                                luszcz "WTF? mega crazy"
                            
                            luszcz "..."

                            jump bal3

                        "{b}Lilith{/b}":
                            show luszcz bal right

                            luszcz "Nie wiem kim jest ta kobieta!"

                            show luszcz bal

                            luszcz "Coś ty za jedna!?"
                            luszcz "Sio odemnie, bo, bo"
                            luszcz "sio"

                            gotka "..!?"
                            gotka "Czyli tak się bawimy!!!?"
                            gotka "To wiesz co!?"

                            luszcz "jajco boom (przepraszam pani gotko...)"

                            gotka "..!"
                            gotka "spierdalaj!"

                            $ gotka_social_link = 9
                            $ gotka_wybory = 0

                            hide gotka
                            hide lilith 
                            show luszcz bal right at slightright
                            show lilith neutral2 at slightleft

                            lilith "..."

                            luszcz "To eee... tańczymy Lilith?"

                            lilith "zatańczmy"

                            scene bg black with fade
                            "{i}Łuszczu i Lilith dołączyli się do reszty tańczących na sali{/i}"
                            "{i}Jednakże ich ruchu były wykonywane jakby od niechcenia i z odrazą{/i}"
                            "{i}Po chwili zmieniła się muzyka, a Łuszczu i Lilith jak najszybciej zeszli z parkietu{/i}"

                            scene bg bal4 with fade
                            $ timer += 15

                            show luszcz bal at slightleft
                            show lilith neutral2 right at slightright

                            lilith "To było...!"
                            lilith "Tak jakby okej"

                            luszcz "Emmm no sorki no nie umiem tanczyć"

                            lilith "emm nie no jest okej"
                            
                            luszcz "..."

                            lilith "..."
                            lilith "To ja wracam do naszego stolika"
                            lilith "Idziesz ze mną?"

                            luszcz "emmmm, jeszcze zobaczę"

                            lilith "Dobrze to jak coś wiesz gdzie mnie szukać"

                            hide lilith
                            show luszcz bal at center

                            luszcz "..."

                            if zyd_social_link > 0:  
                                show luszcz bal at slightleft
                                show shinobu neutral at slightright

                                shinobu "O tu jesteś!"
                                shinobu "Widziałam twój taniec i eeeee widać po tobie"

                                luszcz "..?"

                                luszcz "Co po mnie widać pani Loli?"

                                shinobu "Aggghhhh, SHI-NO-BU, Shinobu się nazywam"

                                luszcz "shinobu"

                                shinobu "bardzo ładnie"

                                luszcz "..."

                                shinobu "..."

                                shinobu "Mój Pan Cię wzywa na spotkanie. Ma do Ciebie pewną poufną sprawę."

                                luszcz "emmm do mnie?"

                                shinobu "Też mnie dziwi, że mój pan chce się zadawać z kimś takim jak ty"

                                luszcz "niemiłe"

                                shinobu "niemiłe, ale prawdziwe"

                                luszcz "..."
                                luszcz "zobaczę może przyjdę"

                                shinobu "mój pan będzie w strefie ViP w sali jadalnej"
                                shinobu "lepiej żebyś przyszedł!"

                                hide shinobu
                                show luszcz bal at center

                                luszcz "ehhh, ciekawe o co może chodzić"

                            if tarczownik_sojusznik == 1 and gotka_social_link < 10:
                                tarczownik "O hej Łuszczu mam sprawę!"

                                show luszcz bal at slightleft
                                show tarczownik neutral at slightright

                                luszcz "O co chodzi?"

                                tarczownik "Eeeeem załatwiłem sobię troszkę towaru..."
                                tarczownik "ale trochę boję się od kogo go dostanę i eee byłbym wdzięczny jeśli poszedłbyś ze mną..."

                                luszcz "Jakiego towaru!?!?"

                                tarczownik "A czy to ważne?"

                                luszcz "TAK!"

                                tarczownik "zobaczysz na miejscu"
                                tarczownik "To pójdziesz ze mną?"

                                luszcz "eeee zobaczę"

                                tarczownik "To jak coś czekam przy toaletach."

                                hide tarczownik
                                show luszcz bal at center

                                luszcz "WTF? mega crazy"
                            
                            luszcz "..."

                            jump bal3

                else:
                    if toxic_pea_social_link >= 2 and toxic_pea_social_link < 6 and gotka_szpont == 1:
                        show luszcz bal at slightleft
                        show gotka neutral right at slightright

                        gotka "Zatańczymy moja świnko morska?"

                        show toxic_pea neutral right at left
                        show luszcz bal right at center
                        show gotka neutral right at right

                        toxic "EMMMMM WHAT THE SIGMA!!!!?"
                        toxic "Co to za baba Łuszczu?"

                        show luszcz bal at center
                        with vpunch
                        gotka "Co to za nie miły facet Łuszczu!!?!?"

                        luszcz "(oj joj)"

                        menu:
                            "{b}Co robić?{/b}"

                            "{b}Graj o pełną stawkę{/b}":
                                luszcz "emmm, bo wiecie..."

                                show luszcz bal right

                                luszcz "Ja kiedyś oglądałem takie jedno animu..."

                                show luszcz bal

                                luszcz "i w tym animu był własnie taki wątek, że..."

                                show luszcz bal right

                                luszcz "chłopowi ujebało ręke i ojca, a matka stała się bardziej upośledzona niż była"

                                show luszcz bal

                                luszcz "i chłop miał załamkę"

                                show luszcz bal right

                                luszcz "i żone"

                                show luszcz bal

                                luszcz "ale żona była w domu"

                                show luszcz bal right

                                luszcz "a załamka była teraz"

                                show luszcz bal

                                luszcz "i wtedy do tego gościa przyszła jego 40 letnia mistrzyni, która ma tak naprawde 20 lat, bo jej rasa stażeje sie 2 razy wolniej nirz ludzie"

                                show luszcz bal right

                                luszcz "i ona go wyruchała na pocieszenie!"

                                show luszcz bal

                                luszcz "i on ją też wziął za żone!"

                                show luszcz bal right

                                luszcz "i od teraz miał dużą 3 osobową familje i żyli długo i szczęśliwie! KONIEC"

                                show luszcz bal

                                gotka "..."

                                show luszcz bal right

                                toxic "..."

                                show luszcz bal

                                luszcz "To co powiecie na trójkącik?"

                                gotka "A spierdalaj z nami koniec!"

                                $ gotka_social_link = 9
                                $ gotka_wybory = 0
                                hide gotka

                                luszcz "..."
                                show luszcz bal right 

                                toxic "z nami również"

                                play sound "audio/sfx/plucie.mp3"

                                "{i}Toxic Pea pluje Łuszczowi na twarz obślizgłą kartką{/i}"

                                toxic "spierdalaj"

                                hide toxic_pea 
                                show luszcz bal right at center

                                "{i}Łuszcz zdejmuje kartkę z twarzy i zaczyna ją czytać{/i}"

                                luszcz "“Ja, Toxic Pea, oświadczam że podpisuję się pod agendę obywatela Skały Macieja Cwela Łuszcza. Jestem wdzięczny za jego usługi seksualne, w tym palcowanie czy seks analny oraz miauczenie w ich procesie. Ten papier może być użyty jako głos w dowolnym głosowaniu jaki Maciej Cwel Łuszcz sobie wymarzy.”"
                                luszcz "…"
                                luszcz "Heh, pżynajmniej chociaż tyle."
                                luszcz "Niech ja to tylko wyczyszczę"

                                "{i}*siioooooooorb*{/i}"

                                luszcz "Jest szansa rze będę tęsknić za tym smakiem."

                                $ toxic_pea_social_link = 6
                                $ toxic_pea_wybory = 2
                                $ toxic_limit = 1
                                $ timer += 15

                                luszcz "..."

                                if zyd_social_link > 0:
                                    show luszcz bal at slightleft
                                    show shinobu neutral at slightright

                                    shinobu "Emmm halo"

                                    luszcz "..."

                                    shinobu "Widziałam, widziałam tą scene i eeee wszystko okej?"

                                    luszcz "emmm"
                                    luszcz "..."

                                    luszcz "nieee, znaczy tak oki, dzięki pani Loli"

                                    shinobu "Shinobu się nazywam"

                                    luszcz "shinobu"

                                    shinobu "..."

                                    luszcz "..."

                                    shinobu "Mój Pan Cię wzywa na spotkanie. Ma do Ciebie pewną poufną sprawę."

                                    luszcz "emmm do mnie?"

                                    shinobu "Też mnie to dziwi"

                                    luszcz "..."

                                    shinobu "..."

                                    luszcz "..."
                                    luszcz "zobaczę może przyjdę"

                                    shinobu "mój pan będzie w strefie ViP w sali jadalnej"
                                    shinobu "fajnie jakbyś przyszedł!"

                                    hide shinobu
                                    show luszcz bal at center

                                    luszcz "ciekawe o co może chodzić"

                                if tarczownik_sojusznik == 1 and gotka_social_link < 10:
                                    tarczownik "O hej Łuszczu mam sprawę!"

                                    show luszcz bal at slightleft
                                    show tarczownik neutral at slightright

                                    luszcz "O co chodzi?"

                                    tarczownik "Eeeeem załatwiłem sobię troszkę towaru..."
                                    tarczownik "ale trochę boję się od kogo go dostanę i eee byłbym wdzięczny jeśli poszedłbyś ze mną..."

                                    luszcz "Jakiego towaru!?!?"

                                    tarczownik "A czy to ważne?"

                                    luszcz "TAK!"

                                    tarczownik "zobaczysz na miejscu"
                                    tarczownik "To pójdziesz ze mną?"

                                    luszcz "eeee zobaczę"

                                    tarczownik "To jak coś czekam przy toaletach."

                                    hide tarczownik
                                    show luszcz bal at center

                                    luszcz "WTF? mega crazy"
                                
                                luszcz "..."

                                jump bal3

                            "{b}Gotka{/b}":
                                luszcz "Nie mam pojęcia mój ty wilku alfa"

                                show luszcz bal right

                                luszcz "sio, akysz ty, ty głupi clankerze"

                                toxic "ahh tak się bawimy?"

                                play sound "audio/sfx/plucie.mp3"

                                "{i}Toxic Pea pluje Łuszczowi na twarz obślizgłą kartką{/i}"

                                toxic "Nara."

                                hide toxic_pea 
                                show luszcz bal at slightleft
                                show gotka neutral right at slightright

                                "{i}Łuszcz zdejmuje kartkę z twarzy i zaczyna ją czytać{/i}"

                                luszcz "(“Ja, Toxic Pea, oświadczam że podpisuję się pod agendę obywatela Skały Macieja Cwela Łuszcza. Jestem wdzięczny za jego usługi seksualne, w tym palcowanie czy seks analny oraz miauczenie w ich procesie. Ten papier może być użyty jako głos w dowolnym głosowaniu jaki Maciej Cwel Łuszcz sobie wymarzy.”)"
                                luszcz "…"
                                luszcz "(Heh, pżynajmniej tyle)"
                                luszcz "(Niech ja to tylko wyczyszczę)"

                                "{i}*siioooooooorb*{/i}"

                                luszcz "(Jest szansa rze będę tęsknić za tym smakiem.)"

                                $ toxic_pea_social_link = 6
                                $ toxic_pea_wybory = 2
                                $ toxic_limit = 1

                                show luszcz bal 
                                luszcz "Jezu co za wariat"

                                gotka "..."

                                luszcz "No serio go nie znam, przecież WTF co za człwowiek z niego!"

                                gotka "..."

                                luszcz "eee yyyyy ee TAŃCZYMY?"

                                gotka "..."
                                gotka "niech będzie"
                                gotka "ale od teraz mam cię cały czas na oku"

                                scene bg black with fade
                                "{i}Łuszczu i Gotka dołączyli się do reszty tańczących na sali{/i}"
                                "{i}Jednakże ich ruchu były wykonywane jakby od niechcenia i z odrazą{/i}"
                                "{i}Po chwili zmieniła się muzyka, a Łuszczu i Gotka jak najszybciej zeszli z parkietu{/i}"

                                scene bg bal4 with fade
                                $ timer += 15
                                show luszcz bal at slightleft
                                show gotka neutral right at slightright

                                gotka "To było...!"
                                gotka "Doprawdy żałosne, jezus maria jak można tak wszystko zjebać!"

                                luszcz "Emmm no sorki no..."

                                gotka "ehhh szkoda strzępić ryja"
                                
                                if gotka_social_link >= 1 and gotka_social_link < 10 and tarczownik_social_link >= 1 and tarczownik_social_link <= 2:
                                    gotka "A właśnie Łuszczu, jest sprawa"
                                    gotka "Potrzebuję, żebyś gdzieś ze mną poszedł"
                                    gotka "Nie wystawisz przecież MNIE, swojej dziewczyny co nie?"

                                    luszcz "emmm sorki jeszcze zobaczę mój alfa wilku"

                                    gotka "Łuszczu!"

                                    luszcz "No spróbuję, no raczej tak..."

                                    gotka "To czekam przy toaletach"
                                    gotka "Jak będziesz gotowy to przyjdź"

                                    hide gotka
                                    show luszcz bal at center

                                    luszcz "ufff"
                                
                                else:
                                    luszcz "..."

                                    gotka "..."
                                    gotka "To ja wracam do naszego stolika"
                                    gotka "Idziesz ze mną?"

                                    luszcz "emmmm, jeszcze zobaczę"

                                    gotka "Dobrze to jak coś wiesz gdzie mnie szukać"

                                    hide gotka
                                    show luszcz bal at center

                                    luszcz "..."
                                
                                if zyd_social_link > 0:
                                    show luszcz bal at slightleft
                                    show shinobu neutral at slightright

                                    shinobu "O tu jesteś!"
                                    shinobu "Widziałam twój taniec i eeeee widać po tobie"

                                    luszcz "..?"

                                    luszcz "Co po mnie widać pani Loli?"

                                    shinobu "Aggghhhh, SHI-NO-BU, Shinobu się nazywam"

                                    luszcz "shinobu"

                                    shinobu "bardzo ładnie"

                                    luszcz "..."

                                    shinobu "..."

                                    shinobu "Mój Pan Cię wzywa na spotkanie. Ma do Ciebie pewną poufną sprawę."

                                    luszcz "emmm do mnie?"

                                    shinobu "Też mnie dziwi, że mój pan chce się zadawać z kimś takim jak ty"

                                    luszcz "niemiłe"

                                    shinobu "niemiłe, ale prawdziwe"

                                    luszcz "..."
                                    luszcz "zobaczę może przyjdę"

                                    shinobu "mój pan będzie w strefie ViP w sali jadalnej"
                                    shinobu "lepiej żebyś przyszedł!"

                                    hide shinobu
                                    show luszcz bal at center

                                    luszcz "ehhh, ciekawe o co może chodzić"

                                if tarczownik_sojusznik == 1 and gotka_social_link < 10:
                                    tarczownik "O hej Łuszczu mam sprawę!"

                                    show luszcz bal at slightleft
                                    show tarczownik neutral at slightright

                                    luszcz "O co chodzi?"

                                    tarczownik "Eeeeem załatwiłem sobię troszkę towaru..."
                                    tarczownik "ale trochę boję się od kogo go dostanę i eee byłbym wdzięczny jeśli poszedłbyś ze mną..."

                                    luszcz "Jakiego towaru!?!?"

                                    tarczownik "A czy to ważne?"

                                    luszcz "TAK!"

                                    tarczownik "zobaczysz na miejscu"
                                    tarczownik "To pójdziesz ze mną?"

                                    luszcz "eeee zobaczę"

                                    tarczownik "To jak coś czekam przy toaletach."

                                    hide tarczownik
                                    show luszcz bal at center

                                    luszcz "WTF? mega crazy"
                                
                                luszcz "..."

                                jump bal3

                            "{b}Toxic Pea{/b}":
                                show luszcz bal right

                                luszcz "Nie wiem kim jest ta kobieta!"

                                show luszcz bal

                                luszcz "Coś ty za jedna!?"
                                luszcz "Sio odemnie, bo mi chłopaka straszysz"
                                luszcz "akysz"

                                gotka "..!?"
                                gotka "Czyli tak się bawimy!!!?"
                                gotka "To wiesz co!?"

                                luszcz "jajco boom (przepraszam pani gotko...)"

                                gotka "..!"
                                gotka "spierdalaj!"

                                $ gotka_social_link = 9
                                $ gotka_wybory = 0

                                hide gotka
                                hide toxic_pea 
                                show luszcz bal right at slightright
                                show toxic_pea neutral right at slightleft

                                toxic "..."

                                luszcz "To eee... tańczymy tatusiu?"

                                toxic "..."
                                toxic "tańczymy..."

                                scene bg black with fade
                                "{i}Łuszczu i Toxic Pea dołączyli się do reszty tańczących na sali{/i}"
                                "{i}Jednakże ich ruchu były wykonywane jakby od niechcenia i z odrazą{/i}"
                                "{i}Po chwili zmieniła się muzyka, a Łuszczu i Toxic Pea jak najszybciej zeszli z parkietu{/i}"

                                scene bg bal4 with fade
                                $ timer += 15

                                show luszcz bal at slightleft
                                show toxic_pea neutral at slightright

                                toxic "To było...!"
                                toxic "Doprawdy żałosne, jezus maria jak można tak wszystko zjebać!"

                                luszcz "Emmm no sorki no..."

                                toxic "ehhh szkoda strzępić ryja"
                                
                                luszcz "..."

                                toxic "..."
                                toxic "To ja wracam do naszego stolika"
                                toxic "Idziesz ze mną?"

                                luszcz "emmmm, jeszcze zobaczę"

                                toxic "Dobrze to jak coś wiesz gdzie mnie szukać"

                                hide toxic_pea
                                show luszcz bal at center

                                luszcz "..."

                                if zyd_social_link > 0:
                                    show luszcz bal at slightleft
                                    show shinobu neutral at slightright

                                    shinobu "O tu jesteś!"
                                    shinobu "Widziałam twój taniec i eeeee widać po tobie"

                                    luszcz "..?"

                                    luszcz "Co po mnie widać pani Loli?"

                                    shinobu "Aggghhhh, SHI-NO-BU, Shinobu się nazywam"

                                    luszcz "shinobu"

                                    shinobu "bardzo ładnie"

                                    luszcz "..."

                                    shinobu "..."

                                    shinobu "Mój Pan Cię wzywa na spotkanie. Ma do Ciebie pewną poufną sprawę."

                                    luszcz "emmm do mnie?"

                                    shinobu "Też mnie dziwi, że mój pan chce się zadawać z kimś takim jak ty"

                                    luszcz "niemiłe"

                                    shinobu "niemiłe, ale prawdziwe"

                                    luszcz "..."
                                    luszcz "zobaczę może przyjdę"

                                    shinobu "mój pan będzie w strefie ViP w sali jadalnej"
                                    shinobu "lepiej żebyś przyszedł!"

                                    hide shinobu
                                    show luszcz bal at center

                                    luszcz "ehhh, ciekawe o co może chodzić"

                                if tarczownik_sojusznik == 1 and gotka_social_link < 10:
                                    tarczownik "O hej Łuszczu mam sprawę!"

                                    show luszcz bal at slightleft
                                    show tarczownik neutral at slightright

                                    luszcz "O co chodzi?"

                                    tarczownik "Eeeeem załatwiłem sobię troszkę towaru..."
                                    tarczownik "ale trochę boję się od kogo go dostanę i eee byłbym wdzięczny jeśli poszedłbyś ze mną..."

                                    luszcz "Jakiego towaru!?!?"

                                    tarczownik "A czy to ważne?"

                                    luszcz "TAK!"

                                    tarczownik "zobaczysz na miejscu"
                                    tarczownik "To pójdziesz ze mną?"

                                    luszcz "eeee zobaczę"

                                    tarczownik "To jak coś czekam przy toaletach."

                                    hide tarczownik
                                    show luszcz bal at center

                                    luszcz "WTF? mega crazy"
                                
                                luszcz "..."

                                jump bal3

                    else:
                        if lilith_social_link == 2:
                            show luszcz bal at slightleft
                            show lilith neutral2 right at slightright

                            lilith "Zatańczymy mój kochany?"

                            luszcz "Z przyjemnością!"
                            scene bg black with fade
                            "{i}Łuszczu i Lilith zaczęli sunąć po sali tanecznym krokiem{/i}"
                            "{i}Ich ruchu były wykonywane z taką gracją, iż cała sala zamarła w zachwycie i zdziwieniu nad nimi{/i}"
                            "{i}Po chwili jednak ludzie zaczeli się dołączać, a Łuszczu i Lilith mogli ich prowadzić w tańcu{/i}"

                            scene bg bal4 with fade
                            $ timer += 15
                            show luszcz bal at slightleft
                            show lilith neutral3 right at slightright

                            lilith "Ohhhh, to było takie cudowne Łuszczu!"
                            lilith "Nie wiedziałam, że potrafisz tak dobrze tańczyć!"

                            if duda_social_link >= 1:
                                luszcz "Emmm nie umiem, ale pewnego razu jeden bardzo madry człowiek powiedział mi, że trzeba się uczyć wszędzie i w każdej sytuacji"
                                luszcz "Więc kopiowałem twoje ruchy i jakoś wyszło..."

                                lilith "To musiałbyć naprawdę mądry człowiek!"

                            else:
                                luszcz "Emmm no coś tam troszkę umiem"

                                lilith "To było wyśmienite, musisz mieć talent!"

                            luszcz "no tak"

                            lilith "..."
                            lilith "To ja wracam do naszego stolika"
                            lilith "Idziesz ze mną?"

                            luszcz "emmmm, jeszcze zobaczę"

                            lilith "Dobrze to jak coś wiesz gdzie mnie szukać"

                            hide lilith
                            show luszcz bal at center

                            luszcz "..."

                            if zyd_social_link > 0:
                                show luszcz bal at slightleft
                                show shinobu neutral at slightright

                                shinobu "O tu jesteś!"
                                shinobu "Widziałam twój taniec i eeee wyglądał troche dziwnie, ale napewno nie był zły"

                                luszcz "yyy eee dziękuje pani Loli?"

                                shinobu "Ehhhh, SHI-NO-BU, Shinobu się nazywam"

                                luszcz "shinobu"

                                shinobu "bardzo ładnie"

                                luszcz "..."

                                shinobu "Mój Pan Cię wzywa na spotkanie. Ma do Ciebie pewną poufną sprawę."

                                luszcz "emmm do mnie?"

                                shinobu "Też mnie dziwi, że mój pan chce się zadawać z kimś takim jak ty"

                                luszcz "niemiłe"

                                shinobu "niemiłe, ale prawdziwe"

                                luszcz "..."
                                luszcz "zobaczę może przyjdę"

                                shinobu "mój pan będzie w strefie ViP w sali jadalnej"
                                shinobu "lepiej żebyś przyszedł!"

                                hide shinobu
                                show luszcz bal at center

                                luszcz "ehhh, ciekawe o co może chodzić"

                            if gotka_social_link >= 1 and gotka_social_link < 10 and tarczownik_social_link >= 1 and tarczownik_social_link <= 2:
                                gotka "Ej Łuszczu!"
                                
                                show luszcz bal at slightleft
                                show gotka neutral right at slightright

                                gotka "Masz dla mnie chwilkę?"

                                luszcz "Ja!?"

                                gotka "Tak, ty!"
                                gotka "Potrzebuję, żebyś gdzieś ze mną poszedł"

                                luszcz "emmm zobaczę mamo, bo mam coś innego jeszcze do zrobienia"

                                gotka "Dobrze, będę czekała przy toaletach"

                                hide gotka
                                show luszcz bal at center

                                luszcz "crazy!"

                            if tarczownik_sojusznik == 1 and gotka_social_link < 10:
                                tarczownik "O hej Łuszczu mam sprawę!"

                                show luszcz bal at slightleft
                                show tarczownik neutral at slightright

                                luszcz "O co chodzi?"

                                tarczownik "Eeeeem załatwiłem sobię troszkę towaru..."
                                tarczownik "ale trochę boję się od kogo go dostanę i eee byłbym wdzięczny jeśli poszedłbyś ze mną..."

                                luszcz "Jakiego towaru!?!?"

                                tarczownik "A czy to ważne?"

                                luszcz "TAK!"

                                tarczownik "zobaczysz na miejscu"
                                tarczownik "To pójdziesz ze mną?"

                                luszcz "eeee zobaczę"

                                tarczownik "To jak coś czekam przy toaletach."

                                hide tarczownik
                                show luszcz bal at center

                                luszcz "WTF? mega crazy"
                            
                            luszcz "..."

                            jump bal3
                        else:
                            if toxic_pea_social_link >= 2 and toxic_pea_social_link < 6:
                                show luszcz bal at slightleft
                                show toxic_pea neutral at slightright

                                toxic "Zatańczymy Macieju_Rel?"

                                luszcz "Emmmm"
                                luszcz "(Trochę to gejowe, ale chyba nie mogę wybżydzać)"
                                luszcz "Jasne"

                                scene bg black with fade
                                "{i}Łuszczu i Toxic Pea zaczęli sunąć po sali tanecznym krokiem{/i}"
                                "{i}Ich ruchu były wykonywane z taką gracją, iż cała sala zamarła w zachwycie nad nimi{/i}"
                                "{i}Po chwili jednak ludzie zaczeli się dołączać, a Łuszczu i Toxic Pea mogli ich prowadzić w tańcu{/i}"

                                scene bg bal4 with fade
                                $ timer += 15
                                show luszcz bal at slightleft
                                show toxic_pea neutral at slightright

                                toxic "Ohhhh, to było takie cudowne mój ty kociaku!"
                                toxic "Nie wiedziałam, że potrafisz tak dobrze tańczyć!"

                                if duda_social_link >= 1:
                                    luszcz "Emmm nie umiem, ale pewnego razu jeden bardzo madry człowiek powiedział mi, że trzeba się uczyć wszędzie i w każdej sytuacji"
                                    luszcz "Więc kopiowałem twoje ruchy i jakoś wyszło..."

                                    toxic "To musiałbyć naprawdę mądry człowiek!"

                                else:
                                    luszcz "Emmm no coś tam troszkę umiem"

                                    toxic "To było wyśmienite, musisz mieć talent!"
                                
                                luszcz "no tak"

                                toxic "..."
                                toxic "To ja wracam do naszego stolika stolika czy coś"
                                toxic "Idziesz ze mną?"

                                luszcz "emmmm, jeszcze zobaczę"

                                toxic "Dobrze to jak coś wiesz gdzie mnie szukać"
                                
                                show toxic_pea at center

                                "{i}Toxic Pea klepnął Łuszczu w pośladek{/i}"

                                hide toxic_pea
                                show luszcz bal at center

                                luszcz "eghhh"

                                if zyd_social_link > 0:
                                    show luszcz bal at slightleft
                                    show shinobu neutral at slightright

                                    shinobu "O tu jesteś!"
                                    shinobu "Widziałam twój taniec i eeee nie wiedziałam, że jednak gustujesz w facetach, ale no taniec napewno nie był zły"

                                    luszcz "yyy eee dziękuje pani Loli?"

                                    shinobu "Ehhhh, SHI-NO-BU, Shinobu się nazywam"

                                    luszcz "shinobu"

                                    shinobu "bardzo ładnie"

                                    luszcz "..."

                                    shinobu "Mój Pan Cię wzywa na spotkanie. Ma do Ciebie pewną poufną sprawę."

                                    luszcz "emmm do mnie?"

                                    shinobu "Też mnie dziwi, że mój pan chce się zadawać z kimś takim jak ty"

                                    luszcz "niemiłe"

                                    shinobu "niemiłe, ale prawdziwe"

                                    luszcz "..."
                                    luszcz "zobaczę może przyjdę"

                                    shinobu "mój pan będzie w strefie ViP w sali jadalnej"
                                    shinobu "lepiej żebyś przyszedł!"

                                    hide shinobu
                                    show luszcz bal at center

                                    luszcz "ehhh, ciekawe o co może chodzić"

                                if gotka_social_link >= 1 and gotka_social_link < 10 and tarczownik_social_link >= 1 and tarczownik_social_link <= 2:
                                    gotka "Ej Łuszczu!"
                                    
                                    show luszcz bal at slightleft
                                    show gotka neutral right at slightright

                                    gotka "Masz dla mnie chwilkę?"

                                    luszcz "Ja!?"

                                    gotka "Tak, ty!"
                                    gotka "Potrzebuję, żebyś gdzieś ze mną poszedł"

                                    luszcz "emmm zobaczę mamo, bo mam coś innego jeszcze do zrobienia"

                                    gotka "Dobrze, będę czekała przy toaletach"

                                    hide gotka
                                    show luszcz bal at center

                                    luszcz "crazy!"

                                if tarczownik_sojusznik == 1 and gotka_social_link < 10:
                                    tarczownik "O hej Łuszczu mam sprawę!"

                                    show luszcz bal at slightleft
                                    show tarczownik neutral at slightright

                                    luszcz "O co chodzi?"

                                    tarczownik "Eeeeem załatwiłem sobię troszkę towaru..."
                                    tarczownik "ale trochę boję się od kogo go dostanę i eee byłbym wdzięczny jeśli poszedłbyś ze mną..."

                                    luszcz "Jakiego towaru!?!?"

                                    tarczownik "A czy to ważne?"

                                    luszcz "TAK!"

                                    tarczownik "zobaczysz na miejscu"
                                    tarczownik "To pójdziesz ze mną?"

                                    luszcz "eeee zobaczę"

                                    tarczownik "To jak coś czekam przy toaletach."

                                    hide tarczownik
                                    show luszcz bal at center

                                    luszcz "WTF? mega crazy"
                                
                                luszcz "..."

                                jump bal3
                            else:
                                if gotka_szpont == 1 and gotka_social_link < 10:
                                    show luszcz bal at slightleft
                                    show gotka neutral right at slightright

                                    gotka "Zatańczymy moja świnko morska?"

                                    luszcz "Oczywiście, że tak gigasigmo!"
                                    scene bg black with fade
                                    "{i}Łuszczu i Gotka zaczęli sunąć po sali tanecznym krokiem{/i}"
                                    "{i}Ich ruchu były wykonywane z taką gracją, iż cała sala zamarła w zachwycie nad nimi{/i}"
                                    "{i}Po chwili jednak ludzie zaczeli się dołączać, a Łuszczu i Gotka mogli ich prowadzić w tańcu{/i}"

                                    scene bg bal4 with fade
                                    $ timer += 15
                                    show luszcz bal at slightleft
                                    show gotka neutral right at slightright

                                    gotka "Ohhhh, to było takie cudowne Łuszczu!"
                                    gotka "Nie wiedziałam, że potrafisz tak dobrze tańczyć!"

                                    if duda_social_link >= 1:
                                        luszcz "Emmm nie umiem, ale pewnego razu jeden bardzo madry człowiek powiedział mi, że trzeba się uczyć wszędzie i w każdej sytuacji"
                                        luszcz "Więc kopiowałem twoje ruchy i jakoś wyszło..."

                                        gotka "To musiałbyć naprawdę mądry człowiek!"

                                    else:
                                        luszcz "Emmm no coś tam troszkę umiem"

                                        gotka "To było wyśmienite, musisz mieć talent!"
                                    
                                    if gotka_social_link >= 1 and gotka_social_link < 10 and tarczownik_social_link >= 1 and tarczownik_social_link <= 2:
                                        gotka "A właśnie Łuszczu, jest sprawa"
                                        gotka "Potrzebuję, żebyś gdzieś ze mną poszedł"
                                        gotka "Nie wystawisz przecież swojej dziewczyny co nie?"

                                        luszcz "emmm sorki jeszcze zobaczę mój alfa wilku"

                                        gotka "Łuszczu!"

                                        luszcz "No spróbuję, no raczej tak..."

                                        gotka "To czekam przy toaletach"
                                        gotka "Jak będziesz gotowy to przyjdź"

                                        hide gotka
                                        show luszcz bal at center

                                        luszcz "ufff"
                                    
                                    else:
                                        luszcz "no tak"

                                        gotka "..."
                                        gotka "To ja wracam do naszego stolika"
                                        gotka "Idziesz ze mną?"

                                        luszcz "emmmm, jeszcze zobaczę"

                                        gotka "Dobrze to jak coś wiesz gdzie mnie szukać"

                                        hide gotka
                                        show luszcz bal at center

                                        luszcz "..."

                                    if zyd_social_link > 0:
                                        show luszcz bal at slightleft
                                        show shinobu neutral at slightright

                                        shinobu "O tu jesteś!"
                                        shinobu "Widziałam twój taniec i nie powiem, był niezły"

                                        luszcz "Dziękuje pani Loli"

                                        shinobu "Ehhhh, SHI-NO-BU, Shinobu się nazywam"

                                        luszcz "shinobu"

                                        shinobu "bardzo ładnie"

                                        luszcz "..."

                                        shinobu "Mój Pan Cię wzywa na spotkanie. Ma do Ciebie pewną poufną sprawę."

                                        luszcz "emmm do mnie?"

                                        shinobu "Też mnie dziwi, że mój pan chce się zadawać z kimś takim jak ty"

                                        luszcz "niemiłe"

                                        shinobu "niemiłe, ale prawdziwe"

                                        luszcz "..."
                                        luszcz "zobaczę może przyjdę"

                                        shinobu "mój pan będzie w strefie ViP w sali jadalnej"
                                        shinobu "lepiej żebyś przyszedł!"

                                        hide shinobu
                                        show luszcz bal at center

                                        luszcz "ehhh, ciekawe o co może chodzić"

                                    if tarczownik_sojusznik == 1 and gotka_social_link < 10:
                                        tarczownik "O hej Łuszczu mam sprawę!"

                                        show luszcz bal at slightleft
                                        show tarczownik neutral at slightright

                                        luszcz "O co chodzi?"

                                        tarczownik "Eeeeem załatwiłem sobię troszkę towaru..."
                                        tarczownik "ale trochę boję się od kogo go dostanę i eee byłbym wdzięczny jeśli poszedłbyś ze mną..."

                                        luszcz "Jakiego towaru!?!?"

                                        tarczownik "A czy to ważne?"

                                        luszcz "TAK!"

                                        tarczownik "zobaczysz na miejscu"
                                        tarczownik "To pójdziesz ze mną?"

                                        luszcz "eeee zobaczę"

                                        tarczownik "To jak coś czekam przy toaletach."

                                        hide tarczownik
                                        show luszcz bal at center

                                        luszcz "WTF? mega crazy"
                                    
                                    luszcz "..."

                                    jump bal3


                                else:
                                    luszcz "troszke siara, nie ma z kim tańczyć :("
                                    luszcz "Emmm to ja chyba wrócę do stołu..."

                                    $ timer += 15

                                    if zyd_social_link > 0:
                                        shinobu "Stój gdzie stoisz patałachu!"

                                        show luszcz bal at slightleft
                                        show shinobu neutral at slightright

                                        luszcz "O pani Loli."

                                        shinobu "Ehhhh, SHI-NO-BU, Shinobu się nazywam"

                                        luszcz "shinobu"

                                        shinobu "bardzo ładnie"

                                        luszcz "..."

                                        shinobu "Mój Pan Cię wzywa na spotkanie. Ma do Ciebie pewną poufną sprawę."

                                        luszcz "emmm do mnie?"

                                        shinobu "Też mnie dziwi, że mój pan chce się zadawać z takim śmieciem jak ty"

                                        luszcz "niemiłe"

                                        shinobu "niemiłe, ale prawdziwe"

                                        luszcz "..."
                                        luszcz "zobaczę może przyjdę"

                                        shinobu "mój pan będzie w strefie ViP w sali jadalnej"
                                        shinobu "lepiej żebyś przyszedł!"

                                        hide shinobu
                                        show luszcz bal at center

                                    if gotka_social_link >= 1 and gotka_social_link < 10 and tarczownik_social_link >= 1 and tarczownik_social_link <= 2:
                                        gotka "Ej Łuszczu!"
                                        
                                        show luszcz bal at slightleft
                                        show gotka neutral right at slightright

                                        gotka "Masz dla mnie chwilkę?"

                                        luszcz "Ja!?"

                                        gotka "Tak, ty!"
                                        gotka "Potrzebuję, żebyś gdzieś ze mną poszedł"

                                        luszcz "emmm zobaczę mamo, bo mam coś innego jeszcze do zrobienia"

                                        gotka "Dobrze, będę czekała przy toaletach"

                                        hide gotka
                                        show luszcz bal at center

                                        luszcz "crazy!"
                                    
                                    if tarczownik_sojusznik == 1 and gotka_social_link < 10:
                                        tarczownik "Hej Łuszczu mam sprawę!"

                                        show luszcz bal at slightleft
                                        show tarczownik neutral at slightright

                                        luszcz "O co chodzi?"

                                        tarczownik "Eeeeem załatwiłem sobię troszkę towaru..."
                                        tarczownik "ale trochę boję się od kogo go dostanę i eee byłbym wdzięczny jeśli poszedłbyś ze mną..."

                                        luszcz "Jakiego towaru!?!?"

                                        tarczownik "A czy to ważne?"

                                        luszcz "TAK!"

                                        tarczownik "zobaczysz na miejscu"
                                        tarczownik "To pójdziesz ze mną?"

                                        luszcz "eeee zobaczę"

                                        tarczownik "To jak coś czekam przy toaletach."

                                        hide tarczownik
                                        show luszcz bal at center

                                        luszcz "WTF? mega crazy"
                                    
                                    luszcz "..."

                                    jump bal3
 
    label bal3:
        menu:
            "{b}Co, by tu zrobić?{/b}"

            "{b}Spotkaj się z Ambasadorem{/b}" if 9900 <= timer <= 9915 and zyd_social_link > 0 and btask1 == 0:
                luszcz "(Pójdę zobaczyć po co wzywa mnie Ambasador)"
                jump btask1
            
            "{b}Spotkaj się z Premierem{/b}" if 9930 <= timer <= 9945 and slownik == 1 and nein == 0 and btask3 == 0:
                luszcz "(Pójdę zobaczyć po co wzywa mnie Premier)"
                jump btask3
            
            "{b}Spotkaj się z Tatą{/b}" if 10065 <= timer <= 10080 and btask4 == 0:
                luszcz "(Pójdę zobaczyć do czego potrzebuje mnie tata)"
                jump btask4
            
            "{b}Weź udział w turnieju rycerskim{/b}" if 9945 <= timer <= 9960 and btask5 == 0:
                luszcz "(Ehhh, wezmę udział w tym całym turnieju dla Cida)"
                jump btask5
            
            "{b}Spotkaj się z Żydem{/b}" if timer >= 9915 and timer <= 9930 and zyd_sojusznik == 1 and grzegorz > 0:
                luszcz "(Dobra, pójdę pomóc Żydowi z tym interesem)"
                jump btask6
            
            "{b}Spotkaj się z Yusuke{/b}" if timer >= 9990 and timer <= 10005 and yusuke_social_link >= 1 and yusuke_social_link < 6:
                luszcz "(Pójdę pooglądac ludzi na korytarzu razem z Yusuke)"
                jump btask7
            
            "{b}Spotkaj się z Yusuke{/b}" if timer >= 10110 and timer <= 10125 and yusuke_social_link >= 1 and yusuke_social_link < 6:
                if btask7 == 1:
                    luszcz "(Pójdę znowu pooglądac ludzi na korytarzu razem z Yusuke)"
                else:
                    luszcz "(Pójdę pooglądac ludzi na korytarzu razem z Yusuke)"
                jump btask8

            "{b}Spotkaj się z Gotką{/b}" if 9900 <= timer <= 9915 and gotka_social_link >= 1 and gotka_social_link < 10 and tarczownik_social_link >= 1 and tarczownik_social_link <= 2:
                ""
                jump btask2
            
            "{b}Spotkaj się z Naofumim{/b}" if 9900 <= timer <= 9915 and tarczownik_sojusznik == 1 and gotka_social_link < 10:
                ""
            
            "{b}Wróć do stolika{/b}":
                scene bg black with fade
                jump bal4

    label bal4:
        "stolik"




    label btask1:
        # Eryk-Braun spotkanie
        $ btask1 = 1
        stop music
        scene bg black with fade
        scene bg bal6 with fade
        $ timer += 15
        play music "audio/music/sonata11.mp3"
        $ renpy.music.set_volume(1.0, delay=0.3)
        
        show luszcz bal zorder 12 at left

        luszcz "Emmmm to chyba tutaj..."

        show shinobu neutral at center

        shinobu "o przyszedłeś!"
        shinobu "poczekaj jeszcze chwilkę, mój pan kończy własnie negocjacje"

        scene bg bal6 with fastfade

        show eryk neutral at right
        show tusk neutral right at center
        show nawrocki neutral right at left 

        eryk "No to co, mamy deal?"

        tusk "Mamy deal"
        tusk "Współpraca z Panem to czysta przyjemność"

        show tusk neutral right:
            xalign 0.5
            yalign 1.0
            easeout 0.2 xalign 0.0
        show nawrocki neutral right:
            xalign 0.0
            yalign 1.0
            easeout 0.2 xalign 0.5

        nawrocki "Nie, nie możliwość współpracy z Panem to dar od niebios"

        show tusk neutral right:
            xalign 0.0
            yalign 1.0
            easeout 0.2 xalign 0.5
        show nawrocki neutral right:
            xalign 0.5
            yalign 1.0
            easeout 0.2 xalign 0.0

        tusk "Nein, nein możliwość rozmowy z Panem to dla mnie łaska, na którą nie zasługuję."

        eryk "dobra, dobra już"
        eryk "Macie tu umowę, podpiszcie ją i mi dostarczcie do końca balu"
        
        "{i}Eryk przekazuje umowę gospodarczą Tuskowi{/i}"

        tusk "Tak będzie Panie Ambasadorze"
        nawrocki "Twe życzenie mym rozkazem"

        show tusk neutral:
            xalign 0.5
            yalign 1.0
            easeout 0.35 xalign -0.5

        show nawrocki neutral:
            xalign 0.0
            yalign 1.0
            easeout 0.2 xalign -0.5

        eryk "ehhh, co ja z nimi mam..."

        show shinobu neutral right at center
        show luszcz bal at left

        eryk "Ohhhh Shinobu!"

        shinobu "Przyprowadziłam tego o którego prosiłeś"

        eryk "Witaj Macieju Łuszczu!"

        show luszcz bal:
            xalign 0.0
            yalign 1.0
            easeout 0.2 xalign 0.5

        show shinobu neutral right:
            xalign 0.5
            yalign 1.0
            easeout 0.2 xalign 0.0

        luszcz "Skąd znasz moje imię!?"

        eryk "Dużo o tobie słyszałem Macieju"
        eryk "Podobno nawet zaprzyjaźniłeś się z samym Grzegorzem"

        luszcz "Grzegorzem?"

        eryk "Braunem!"

        if zly_zyd == 1:
            luszcz "Ahhh nie no ja tam tylko z nim wypędziełem jakiegoś głupiego żyda ze sklepu"
            luszcz "Jestem zwolenikiem liberalizmu gospodarczego więc uważam, że jeśli ktoś nie chce komuś czegoś sprzedać to ma do tego pełne prawo!"
        
        else:
            luszcz "Emmmm, nie wiem czy można to nazwać przyjaźnią"
            luszcz "Obiłem mu mordę broniąc jakiegoś żyda przed dyskriminacją i mu to troche zaimponowało."
        
        eryk "Oj tam, oj tam, nie umniejszaj sobie!"

        luszcz "..."

        eryk "A, a, a jaki on teraz jest!?"

        luszcz "Eeeee Braun?"

        luszcz "No nie wiem no zachowuje się jak Braun no"

        eryk "..."

        show shinobu neutral right:
            xalign 0.0
            yalign 1.0
            easeout 0.2 xalign 0.5

        show luszcz bal:
            xalign 0.5
            yalign 1.0
            easeout 0.2 xalign 0.0

        shinobu "Panie, powinieneś mu powiedzieć!"

        eryk "Ale emmm, ale napewno?"

        shinobu "Jeżeli chcesz go odzyskać to będzie potrzebował pomocy tego człowieka"

        eryk "ehhh"

        show luszcz bal:
            xalign 0.0
            yalign 1.0
            easeout 0.2 xalign 0.5

        show shinobu neutral right:
            xalign 0.5
            yalign 1.0
            easeout 0.2 xalign 0.0
        
        eryk "Macieju, prawda jest taka, że ja jestem w związku małżeńskim z Grzegorzem!"

        luszcz "chwila co!???"

        if zly_zyd == 0:
            luszcz "(hmmm choć w sumie podczas naszej walki coś o tym wspomniał)"
        
        eryk "Znaczy jesteśmy teorytycznie w związku małżeńskim"
        eryk "Bo już po ślubie, gdy Grzegorz dowiedział się, że mam korzenie żydowskie i że jestem facetem zostawił mnie i przyleciał tu do Skały"

        luszcz "Jezus maria, co za powalona historia"

        eryk "No trochę rel"
        eryk "Ale wracając do tematu, to mam do Ciebie ogromną prośbę"
        eryk "Czy pomógłbyś mi przekonać Brauna do powrotu do mnie?"

        menu:
            "{b}Czy pomóc Erykowi?{/b}"

            "{b}Tak{/b}":
                luszcz "Dobrze, pomogę Ci"

                eryk "Oh, dziękuję Ci Macieju"

                show shinobu neutral right:
                    xalign 0.0
                    yalign 1.0
                    easeout 0.2 xalign 0.5

                show luszcz bal:
                    xalign 0.5
                    yalign 1.0
                    easeout 0.2 xalign 0.0

                shinobu "W takim razie skoro wszystko ustalone to pospieszmy się zanim Braun opuści Bal!"

                luszcz "Chwila on tu jest!?"

                show shinobu neutral

                shinobu "Tak, użyliśmy podstępu, żeby go zwabić, ale pewnie już wie kto organizuje ten Bal"

                luszcz "To w drogę!"

                play music "audio/music/bal.mp3"
                $ renpy.music.set_volume(0.5, delay=0.3)
                scene bg black with fade
                scene bg bal2 with fade 
                show luszcz bal at center
                show shinobu neutral right at left 
                show eryk neutral at right

                luszcz "Gdzie on jest!?"
                luszcz "..."
                luszcz "Tam widzę go!"

                scene bg bal2 with fastfade 
                $ timer += 15

                show luszcz bal at slightleft
                show braun neutral right at right

                luszcz "Panie Braun niech pan zaczeka!"

                show braun neutral 

                braun "O co chodzi Łuszczu?"

                show shinobu neutral right zorder 3:
                    xalign -0.75
                    yalign 1.0
                    easeout 0.4 xalign 0.0

                show luszcz bal zorder 5:
                    xalign 0.25
                    yalign 1.0
                    easeout 0.2 xalign 0.5

                show eryk neutral right zorder 4:
                    xalign -0.5
                    yalign 1.0
                    easeout 0.4 xalign 0.25

                braun "..."
                braun "Muszę iść."

                show braun neutral right

                luszcz "Braun zaczekaj!"
                luszcz "On się zmienił!"

                show braun neutral

                if zly_zyd == 1:
                    with vpunch
                    braun "Tego nie da się zmienić!"
                    $ renpy.pause(0.2)
                    show braun neutral right zorder 4:
                        xalign 1.0
                        yalign 1.0
                        easeout 0.4 xalign 1.5
                    luszcz "..."
                    show luszcz bal right at right 
                    show eryk neutral at center
                    luszcz "Emmm, chyba naprawdę nie chcę Ciebie znać..."

                    eryk "Ahhh wiedziałem, wiedziałem..."
                    eryk "On jest dla mnie za dobry"
                    eryk "To wszystko moja wina!"
                    eryk "..."
                    eryk "..."
                    eryk "..."
                    eryk "Dziękuje Macieju za chęci, ale muszę na chwile pobyć sam"

                    hide eryk 
                    show shinobu neutral right at slightleft
                    show luszcz bal right at slightright
                    shinobu "..."
                    shinobu "ja, ja chyba za nim pójdę..."
                    shinobu "to eee ja spadam"
                    hide shinobu 
                    show luszcz bal right at center

                    luszcz "..."
                    luszcz "nie wyszły troszke te mediacje"
                    luszcz "..."

                else:
                    $ bralus = 1
                    braun "ahhh czyli już wiesz?"

                    luszcz "Powiedzieli mi..."
                    luszcz "On się naprawde zmienił"
                    luszcz "Daj mu chociaż szansę się wytłumaczyć"

                    braun "..."

                    braun "Gdyby ktoś inny mnie o to spytał to bym odmówił..."
                    braun "Ale dla Ciebie Łuszczu zrobię wyjątek"

                    show luszcz bal zorder 3:
                        xalign 0.5
                        yalign 1.0
                        easeout 0.4 xalign 1.0

                    show braun neutral zorder 5:
                        xalign 1.0
                        yalign 1.0
                        easeout 0.2 xalign 0.75
                    
                    $ renpy.pause(0.3)

                    show luszcz bal right zorder 3

                    eryk "..."

                    braun "..."

                    eryk "proszę wróć"

                    braun "nie mogę"
                    braun "moje przekonania nie pozwalają mi być w związku z żydem"

                    eryk "A jeśli bym nim nie był?"

                    braun "..!?"
                    braun "Jak to?"

                    eryk "Po tym jak nas opuściłeś zacząłem starania o obywatelstwo japońskie..."
                    eryk "i tak się stało, teraz jestem japończykiem."

                    braun "naprawde!?!?!?"
                    braun "..."
                    braun "ale nadal jesteś mężczyzną..."

                    eryk "a co do tego..."

                    show eryk neutral2

                    eryk "to, to też się zmieniło!"

                    luszcz "(Jezus maria, co się dzieje!?)"

                    braun "Ohhh, Eryk..."
                    braun "Eryka..."

                    eryk "Grzegorzu..."

                    show eryk neutral3

                    eryk "Czy wrócisz do mnie?"

                    braun "..."
                    braun "Tak!"

                    eryk "Kocham Cię Grzegorzu!"
                    braun "Też Cię kocham Eryko!"

                    show eryk neutral4 zorder 6:
                        xalign 0.25
                        yalign 1.0
                        easeout 0.5 xalign 0.40
                    
                    show braun neutral zorder 5:
                        xalign 0.75
                        yalign 1.0
                        easeout 0.5 xalign 0.60
                    
                    $ renpy.pause(0.5)

                    scene bg black with fade
                    "{i}Grzegorz Braun i Eryk (Eryka?) pocałowali się{/i}"
                    scene bg bal2 with fade
                    show shinobu neutral right at left 
                    show eryk neutral2 zorder 3:
                        xalign 0.32
                        yalign 1.0
                    show braun neutral zorder 2:
                        xalign 0.68
                        yalign 1.0
                    show luszcz bal right at right 

                    braun "Idę spakować moję rzeczy skarbie"

                    eryk "Dobrze kochany, będe oczekiwała twojego powrotu!"
                    hide braun
                    show eryk neutral2 at center
                    luszcz "emmmm, nie wiedziałem, ze jesteś kobietą..."

                    eryk "Wiedziałem, że Braun ma problem z moją płcią"
                    eryk "Dlatego przeszedłem dla niego korektę płci"

                    luszcz "..."
                    luszcz "Musisz go bardzo kochać"

                    eryk "to prawda"
                    eryk "..."

                    luszcz "..."
                    
                    eryk "To eeee my sobie pójdziemy"
                    eryk "Dzięki za pomoc Macieju"

                    luszcz "emmm nie ma za co"

                    hide shinobu 
                    hide eryk 
                    show luszcz bal right at center

                    luszcz "troche"
                    luszcz "crazy"
                
                if timer >= 9930 and timer <= 9945:
                    tusk "Nein, nein, nein"

                    luszcz "..?"
                    show tusk neutral right at slightleft

                    with hpunch

                    if slownik == 1:
                        "{i}Donald Tusk uderzył Łuszcza z bara wytrącając z jego kieszeni rozmówki polsko-chińskie{/i}"

                        show tusk neutral right at left

                        tusk "Ohhh, Entschuldigung. Ich werde es hochheben."

                        "{i}Donald Tusk pochylił się, by podnieść rozmówki polsko-chińskie, gdy nagle zamarł w miejscu{/i}"

                        tusk "Co... co to jest?"

                        luszcz "Eeeee, a to jedynie moje rozmówki polsko-chiń..."

                        tusk "Tak! Tego potrzebujemy!"

                        if crac == 1:
                            tusk "Młody człowieku, jak się nazy..."
                            tusk "Ohhh, to ty..."

                            luszcz "Tak to ja Panie Premierze"
                            luszcz "Człowiek, którego chcial Pan pobić w lesie!"

                            tusk "..."
                            tusk "Słuchaj młody"
                            tusk "Okazuje się, że bardzo pilnie Ciebie potrzebuję w tym momeńcie"
                            tusk "Dlatego co ty na to, że dam Ci z 2 portfele, a ty w zamian za to zapomnisz o wszystkim i mi pomożesz?"

                            menu:
                                "{b}Zgódź się{/b}":
                                    luszcz "Niech będzie"

                                    tusk "Dobra to masz tu jeden portfel, a drugi dostaniesz po wykonaniu zadania"

                                    $ money += 1
                                    "{i}*1 Portfel został dodany do ekwipunku*{/i}"

                                    tusk "Czekam na Ciebie w sali jadalnej Vip"
                                    tusk "Lepiej żebyś przyszedł!"

                                    hide tusk

                                    luszcz "wtf? co to było?"
                                
                                "{b}Nie zgadzaj się{/b}":
                                    $ nein = 1
                                    luszcz "Nie"

                                    tusk "Jak to nie?"
                                    tusk "Przecież zapłacę Ci!"

                                    luszcz "Nie i huj"

                                    tusk "Ahhh tak?"
                                    tusk "TO! TO!"
                                    tusk "to dowidzenia"

                                    hide tusk
                                    
                                    luszcz "wtf? co to było?"
                                
                                "{b}Negocjuj{/b}":
                                    $ negocjator = 1
                                    luszcz "To za mało, więcej to ja dostaje kieszonkowego"
                                    luszcz "4 portfele i ci pomoge"

                                    tusk "Niech będzie"
                                    tusk "Masz tu 2 portfele z góry"

                                    $ money += 2
                                    "{i}*2 Portfele zostały dodane do ekwipunku*{/i}"

                                    tusk "A pozostałe 2 dostaniesz po robocie"
                                    tusk "Czekam na Ciebie w sali jadalnej Vip"
                                    tusk "Lepiej żebyś przyszedł!"

                                    hide tusk

                                    luszcz "wtf? co to było?"
                        
                        else:
                            tusk "Młody człowieku, jak się nazywasz?"

                            luszcz "Maciej Łuszcz?"

                            tusk "Macieju, państwo Polskie Ciebie potrzebuje!"

                            luszcz "mnie?"

                            tusk "Tak Ciebie!"

                            tusk "Przyjdź jak najszybciej do strefy Vip w jadalni"
                            tusk "Mam dla ciebie misję od której zależą losy kraju!"

                            hide tusk

                            luszcz "wtf? co to było?"


                    else:   
                        "{i}Donald Tusk uderzył Łuszcza z bara{/i}"

                        show tusk neutral right at left

                        tusk "Ohhh, Entschuldigung. Es war nichts Besonderes."

                        if crac == 1 or smolensklil == 1:
                            luszcz "Mr. Tusk? I have a question for you."

                            menu:
                                "{b}Co zrobić?{/b}"

                                "{b}Zaszantażuj Tuska{/b}":
                                    if smolensklil == 1:
                                        luszcz "Co robił Pan 10 kwietnia 2010 roku?"

                                        tusk "Emmmm, nic niezwykłego"

                                        luszcz "Panie Tusku ja wiem"
                                        luszcz "To Pan zasadził niewidzialne brzozy, w które uderzył Tupolew!"

                                        tusk "Jezus maria"
                                        tusk "ciszej, ciszej!"
                                        tusk "Czego chcesz? Dam ci wszystko!"

                                        luszcz "Hajs"
                                        luszcz "Dużo Hajsu!"

                                        tusk "Dobra już, już daje"

                                        $ money += 5
                                        "{i}*do ekwipunku zostało dodane 5 portfeli*{/i}"

                                        tusk "No to eeee ja idę i pamietaj ty o niczym nie wiesz!"

                                        hide tusk

                                        luszcz "kocham szantaż"
                                    else:
                                        if crac == 1:
                                            luszcz "Czemu bije Pan ludzi w lesie?"

                                            tusk "Awwww shit, to ty!"

                                            luszcz "Tak to ja"

                                            tusk "Emmm, emmm słuchaj no młody"
                                            tusk "Każdy musi się czasami jakoś wyluzować tak?"

                                            luszcz "..."

                                            tusk "Dobra zapłacę ci"
                                            tusk "2 portfele i nie ma sprawy"

                                            luszcz "..."
                                            luszcz "niech będzie"

                                            $ money += 2
                                            "{i}*2 Portfele zostały dodane do ekwipunku*{/i}"

                                            tusk "No to ja idę i pamietaj ty o niczym nie wiesz!"

                                            hide tusk

                                            luszcz "kocham szantaż"

                                "{b}Lepiej nie{/b}":
                                    luszcz "jednak nic"

                                    tusk "..?"

                                    hide tusk 

                                    luszcz "debil"

                        else:
                            luszcz "Ez is niet pasat"

                            tusk "..?"

                            hide tusk 

                            luszcz "Aghhhh, wiedziałem, że powinienem bardziej uważać na niemieckim..."

                if timer == 9930 and zyd_sojusznik == 1 and grzegorz > 0:
                    zyd "Łuszczu! Łuszczu!"

                    show zyd neutral at slightleft
                    show luszcz bal right at slightright
                    zyd "Łuszczu jest sprawa!"
                    zyd "Potrzebuję twojej pomocy z pewną sprawą"

                    luszcz "Jaką sprawą?"

                    zyd "Mam interes, duży interes i potrzebuję twojej pomocy!"

                    luszcz "Ahhh rozumiem potrzebujesz, żebym Ci pomógł w negocjacjach!"

                    zyd "Nie, nie co ty"
                    zyd "Potrzebuję jedynie słupa"

                    luszcz "aha..."

                    zyd "To co pomożesz?"

                    luszcz "zobaczę"

                    zyd "To jakby co czekam przy wyjściu"

                    zyd "Nie zawiedź mnie!"

                    hide zyd 
                    show luszcz bal right at center

                    luszcz "że co, że ja niby nie umiem negocjować!?"
                    luszcz "ehhh mega nie miłe"
                
                if timer == 9930:
                    play sound "audio/sfx/door2.mp3"
                    $ gerwazy1 = 1
                    with hpunch
                    "{i}Nagle usłyszałeś dźwięk otwieranych drzwi i zauważyłeś, że ktoś zszedł do piwnicy{/i}"
                    luszcz "WTF? Ciekawe co jest w piwnicy..."
                    luszcz "anyway"

                if timer == 9945 and eminem_sojusznik == 1:
                    cid "Łuszczu! Łuszczu!"

                    show eminem neutral right at slightleft
                    show luszcz bal right at slightright
                    cid "Łuszczu jest turniej!"

                    luszcz "turniej?"
                    luszcz "jaki turniej?"

                    cid "Turniej rycerski!"
                    cid "Na dziedzincu będą walki!"

                    luszcz "Fajnie"
                    luszcz "Bierzesz udział?"

                    cid "Chciałbym, ale nie mogę się ujawniać z moją potęgą"

                    luszcz "A gdybyś był pod przykrywką?"

                    cid "Mysłałem o tym"
                    cid "ale moja BRAKUJĄCA RĘKA za bardzo zdradza kim jestem!"

                    luszcz "..."
                    luszcz "sory"

                    cid "..."
                    cid "Już wiem!"
                    cid "W ramach zadośćuczynienia ty możesz wziąć udział zamiast mnie!"

                    luszcz "Emmm po co?"
                    
                    cid "Bo to fajne jest"
                    cid "ekscytujące"

                    cid "no zobaczysz no będzie bomba!"

                    luszcz "Emmm no nie wiem"
                    luszcz "jeszcze zobaczę"

                    cid "Dobra to jak coś to czekam na dziedzińcu!"

                    hide eminem
                    show luszcz bal right at center

                    luszcz "skibidi gyat"

                luszcz "..."
                jump bal3

            "{b}Nie{/b}":
                luszcz "Emmm nie chciałbym się mieszać w sprawy innych..."

                eryk "Ehhh, no cóż rozumiem"

                eryk "W takim razie żegnaj Macieju"

                luszcz "Dowidzenia, Panie Ambasadorze"

                scene bg black with fade
                scene bg bal7 with fade
                play music "audio/music/bal.mp3"
                $ renpy.music.set_volume(0.75, delay=0.3)
                show luszcz bal at center

                luszcz "emmm co, by tu teraz..."

                if timer >= 9930 and timer <= 9945:
                    tusk "Nein, nein, nein"

                    luszcz "..?"
                    show tusk neutral at slightright

                    with hpunch

                    if slownik == 1:
                        "{i}Donald Tusk uderzył Łuszcza z bara wytrącając z jego kieszeni rozmówki polsko-chińskie{/i}"

                        show tusk neutral at right

                        tusk "Ohhh, Entschuldigung. Ich werde es hochheben."

                        "{i}Donald Tusk pochylił się, by podnieść rozmówki polsko-chińskie, gdy nagle zamarł w miejscu{/i}"

                        tusk "Co... co to jest?"

                        luszcz "Eeeee, a to jedynie moje rozmówki polsko-chiń..."

                        tusk "Tak! Tego potrzebujemy!"

                        if crac == 1:
                            tusk "Młody człowieku, jak się nazy..."
                            tusk "Ohhh, to ty..."

                            luszcz "Tak to ja Panie Premierze"
                            luszcz "Człowiek, którego chcial Pan pobić w lesie!"

                            tusk "..."
                            tusk "Słuchaj młody"
                            tusk "Okazuje się, że bardzo pilnie Ciebie potrzebuję w tym momeńcie"
                            tusk "Dlatego co ty na to, że dam Ci z 2 portfele, a ty w zamian za to zapomnisz o wszystkim i mi pomożesz?"

                            menu:
                                "{b}Zgódź się{/b}":
                                    luszcz "Niech będzie"

                                    tusk "Dobra to masz tu jeden portfel, a drugi dostaniesz po wykonaniu zadania"

                                    $ money += 1
                                    "{i}*1 Portfel został dodany do ekwipunku*{/i}"

                                    tusk "Czekam na Ciebie w sali jadalnej Vip"
                                    tusk "Lepiej żebyś przyszedł!"

                                    hide tusk

                                    luszcz "wtf? co to było?"
                                
                                "{b}Nie zgadzaj się{/b}":
                                    $ nein = 1
                                    luszcz "Nie"

                                    tusk "Jak to nie?"
                                    tusk "Przecież zapłacę Ci!"

                                    luszcz "Nie i huj"

                                    tusk "Ahhh tak?"
                                    tusk "TO! TO!"
                                    tusk "to dowidzenia"

                                    hide tusk
                                    
                                    luszcz "wtf? co to było?"
                                
                                "{b}Negocjuj{/b}":
                                    $ negocjator = 1
                                    luszcz "To za mało, więcej to ja dostaje kieszonkowego"
                                    luszcz "4 portfele i ci pomoge"

                                    tusk "Niech będzie"
                                    tusk "Masz tu 2 portfele z góry"

                                    $ money += 2
                                    "{i}*2 Portfele zostały dodane do ekwipunku*{/i}"

                                    tusk "A pozostałe 2 dostaniesz po robocie"
                                    tusk "Czekam na Ciebie w sali jadalnej Vip"
                                    tusk "Lepiej żebyś przyszedł!"

                                    hide tusk

                                    luszcz "wtf? co to było?"
                        
                        else:
                            tusk "Młody człowieku, jak się nazywasz?"

                            luszcz "Maciej Łuszcz?"

                            tusk "Macieju, państwo Polskie Ciebie potrzebuje!"

                            luszcz "mnie?"

                            tusk "Tak Ciebie!"

                            tusk "Przyjdź jak najszybciej do strefy Vip w jadalni"
                            tusk "Mam dla ciebie misję od której zależą losy kraju!"

                            hide tusk

                            luszcz "wtf? co to było?"


                    else:   
                        "{i}Donald Tusk uderzył Łuszcza z bara{/i}"

                        show tusk neutral at right

                        tusk "Ohhh, Entschuldigung. Es war nichts Besonderes."

                        if crac == 1 or smolensklil == 1:
                            luszcz "Mr. Tusk? I have a question for you."

                            menu:
                                "{b}Co zrobić?{/b}"

                                "{b}Zaszantażuj Tuska{/b}":
                                    if smolensklil == 1:
                                        luszcz "Co robił Pan 10 kwietnia 2010 roku?"

                                        tusk "Emmmm, nic niezwykłego"

                                        luszcz "Panie Tusku ja wiem"
                                        luszcz "To Pan zasadził niewidzialne brzozy, w które uderzył Tupolew!"

                                        tusk "Jezus maria"
                                        tusk "ciszej, ciszej!"
                                        tusk "Czego chcesz? Dam ci wszystko!"

                                        luszcz "Hajs"
                                        luszcz "Dużo Hajsu!"

                                        tusk "Dobra już, już daje"

                                        $ money += 5
                                        "{i}*do ekwipunku zostało dodane 5 portfeli*{/i}"

                                        tusk "No to eeee ja idę i pamietaj ty o niczym nie wiesz!"

                                        hide tusk

                                        luszcz "kocham szantaż"
                                    else:
                                        if crac == 1:
                                            luszcz "Czemu bije Pan ludzi w lesie?"

                                            tusk "Awwww shit, to ty!"

                                            luszcz "Tak to ja"

                                            tusk "Emmm, emmm słuchaj no młody"
                                            tusk "Każdy musi się czasami jakoś wyluzować tak?"

                                            luszcz "..."

                                            tusk "Dobra zapłacę ci"
                                            tusk "2 portfele i nie ma sprawy"

                                            luszcz "..."
                                            luszcz "niech będzie"

                                            $ money += 2
                                            "{i}*2 Portfele zostały dodane do ekwipunku*{/i}"

                                            tusk "No to ja idę i pamietaj ty o niczym nie wiesz!"

                                            hide tusk

                                            luszcz "kocham szantaż"

                                "{b}Lepiej nie{/b}":
                                    luszcz "jednak nic"

                                    tusk "..?"

                                    hide tusk 

                                    luszcz "debil"

                        else:
                            luszcz "Ez is niet pasat"

                            tusk "..?"

                            hide tusk 

                            luszcz "Aghhhh, wiedziałem, że powinienem bardziej uważać na niemieckim..."

                if timer >= 9915 and timer <= 9930 and zyd_sojusznik == 1 and grzegorz > 0:
                    zyd "Łuszczu! Łuszczu!"

                    show zyd neutral right at slightright
                    show luszcz bal at slightleft
                    zyd "Łuszczu jest problem!"
                    zyd "Potrzebuję twojej pomocy z pewną sprawą"

                    luszcz "Jaką sprawą?"

                    zyd "Mam interes, duży interes i potrzebuję twojej pomocy!"

                    luszcz "Ahhh rozumiem potrzebujesz, żebym Ci pomógł w negocjacjach!"

                    zyd "Nie, nie co ty"
                    zyd "Potrzebuję jedynie słupa"

                    luszcz "aha..."

                    zyd "To co pomożesz?"

                    luszcz "zobaczę"

                    zyd "To jakby co czekam przy wyjściu"

                    zyd "Nie zawiedź mnie!"

                    hide zyd 
                    show luszcz bal at center

                    luszcz "że co, że ja niby nie umiem negocjować!?"
                    luszcz "ehhh mega nie miłe"
                
                if timer == 9930:
                    play sound "audio/sfx/door2.mp3"
                    $ gerwazy1 = 1
                    with hpunch
                    "{i}Nagle usłyszałeś dźwięk otwieranych drzwi i zauważyłeś, że ktoś zszedł do piwnicy{/i}"
                    luszcz "WTF? Ciekawe co jest w piwnicy..."
                    luszcz "anyway"
                
                luszcz "..."
                jump bal3
    
    label btask2:
        # Handel Dragami
        $ btask2 = 1
        stop music
        scene bg black with fade
        scene bg bal8 with fade
        $ timer += 15
        play music "audio/music/chopin.mp3"
        $ renpy.music.set_volume(1.0, delay=0.3)
        
        show luszcz bal zorder 12 at center

        if gotka_szpont == 1:
            luszcz "No i gdzie jest moja Gigasigma?"
        else:
            luszcz "No i gdzie jest Gotka?"

        show gotka neutral right at slightright
        show luszcz bal at slightleft

        gotka "O już jesteś!"
        gotka "Klient powinien być lada chwila"

        luszcz "Jaki klient?"

        gotka "A właśnie, bo zapomniałam Ci powiedzieć"
        gotka "Czasami dorabiam sobię sprzedając jakieś narkotyki po godzinach"
        gotka "i dziś jeden klientów umówił się ze mną na zakup podczas Balu"

        luszcz "Jezus maria"
        luszcz "mogłaś, mogłaś mówić wcześniej!"

        gotka "Nie bądź dziecko"
        gotka "Każdy kupuje dragi tylko nie każdy o tym wie"

        luszcz "(hmmmm, miałem kiedyś takiego nauczyciela co mówił, że telefon jest jak narkotyk, więc może to i prawda...)"

        show tarczownik neutral right at left 
        show luszcz bal at center
        show gotka neutral right at right

        tarczownik "tu tu ru tu tu"

        show luszcz bal right 

        luszcz "Naofumi? Co ty tu robisz!?"

        tarczownik "Cssssiiiii!"

        if tarczownik_social_link == 1:
            show tarczownik neutral right at slightleft

            tarczownik "Mam, mam tu pewien interes"

            luszcz "emmm, a czy może ten interes zaczyna się na d a kończy na ragi?"

            tarczownik "Skąd wiedziałeś!?"

            show luszcz bal 

            luszcz "To jest on, nasz kupiec"
        
        else:
            show tarczownik neutral right at slightleft

            tarczownik "Pamiętasz jak mówiłem Ci, że chcę sobie ogarnąć trochę towaru?"

            luszcz "Chwila, to ty jesteś tym kupcem!?"

            show luszcz bal

            luszcz "To jest on, nasz kupiec"
        
        show gotka neutral right zorder 5 at center
        show luszcz bal right at right 

        gotka "Hmmm spodziewałam się kogoś, jakby to powiedzieć..."
        gotka "“Bardziej umięśnionego”"

    label btask3:
        # Tłumaczenie traktatu
        $ btask3 = 1
        stop music
        scene bg black with fade
        scene bg bal6 with fade
        $ timer += 15
        play music "audio/music/sonata11.mp3"
        $ renpy.music.set_volume(1.0, delay=0.3)

        show luszcz bal at left

        luszcz "No i gdzie jest Pan Premier?"

        show tusk neutral at slightright

        tusk "O przyszedłeś młody, choć tu szybko, bo mamy sytuacje awaryjną!"

        show luszcz bal at slightleft

        tusk "Otóż więc eeee dostaliśmy od szanownego pana ambasadora Japonii traktat gospodarczy do podpisania"
        tusk "Tylko, jest taki drobniutki problem, że…"

        show nawrocki neutral right at left
        show luszcz bal right at center
        show tusk neutral at right

        nawrocki "Cały jest zapisany w jakimś Bing Chilling i nie wiemy co tu pisze!"

        luszcz "A potrzebujecie wiedzieć co tu pisze?"
        luszcz "Przecież wystarczy podpisać"

        nawrocki "Nein! Ja nic nie podpisuję w ciemno!"

        tusk "W jasno również…"

        show luszcz bal
    
        tusk "Ale przynajmniej szybko łapiesz słówka"

        nawrocki "…"

        tusk "Dobrze, ale wracając do tematu to nie, nie możemy podpisać tego w ciemno!"
        tusk "Musimy chociaż zachowywać pozory poważnego państwa"

        luszcz "…"
        luszcz "Ehhh niech będzie, pokażcie mnie to"

        show luszcz bal right

        nawrocki "Łap młody"

        "{i}*Nawrocki poddaje traktat Łuszczowi*{/i}" 

        luszcz "({font=fonts/NotoSansJP-VariableFont_wght.ttf}日本とポーランドの間の貿易条約{/font})"

        luszcz "(Awww shit, to chyba jakiś upośledzony chiński jest)"

        luszcz "Emmm, panowie, bo to chyba jednak nie jest język chiński..."

        show luszcz bal

        tusk "Wierzymy, że Ci się uda!"

        nawrocki "Dasz rade synu!"

        luszcz "..."

        luszcz "(Chyba muszę sobie jakoś z tym poradzić)"
        luszcz "(Przynajmniej część krzaczków wygląda tak samo jak w słowniku)"
        luszcz "(typu w zdaniu {font=fonts/NotoSansJP-VariableFont_wght.ttf}アニメの30%%はポーランド語になります。{/font} jest, aż JEDEN znaczek, który znam!)"
        luszcz "(I jest to znaczek na język, więc z łatwością mogę się domyśleć, że w zdaniu chodzi o to, aby Polska...)"

        menu:
            "{b}wysłała 30%% polskich dzieci do Japonii na przymusową naukę języka!{/b}":
                luszcz "(wysłała 30%% polskich dzieci do Japonii na przymusową naukę języka!)"
                luszcz "(Tak to jest to.)"

                luszcz "Ekheem"
                luszcz "Musimy wysłać 30%% polskich dzieci do Japonii na przymusową naukę języka!"

                tusk "30%%!?"
                tusk 'Ufff myślałem, że bedzie gorzej.'

                nawrocki "No 30%% to do przeżycia!"
                nawrocki "Czytaj co tam dalej zapisali!"

                luszcz "..."

            "{b}przetłumaczyła 30%% anime na język polski!{/b}":
                $ traktat += 1
                luszcz "(przetłumaczyła 30%% anime na język polski!)"
                luszcz "(Tak to jest to.)"

                luszcz "Ekheem"
                luszcz "Musimy przetłumaczyła 30%% anime na język polski!"

                tusk "Naprawde to tam napisali?"

                nawrocki "Komu to potrzebne?"

                tusk "A dlaczego?"

                luszcz "..."

            "{b}zaczeła obowiązkowo nauczać japońskiego w szkołach!{/b}":
                luszcz "(zaczeła obowiązkowo nauczać japońskiego w szkołach!)"
                luszcz "(A 30%% to eeee na dobry początek czy coś)"
                luszcz "(Tak to jest to.)"

                luszcz "Ekheem"
                luszcz "Musimy zacząć obowiązkowo nauczać japońskiego w szkołach!"

                nawrocki "Ooo mówił mi o tym Trump coś kiedyś"

                tusk "No, było coś, że był w jakiejś Szwajcarii i mówił, że dzięki USA nie mówimy po niemiecku czy japońsku"
                tusk "Ale najwyraźniej się przejęzyczył"

                nawrocki "Nawet najlepszym się zdarza."

                tusk "Dobra, da się to ogarnąć, czytaj co jest dalej"

                luszcz "..."

            "{b}zamkneła 30%% ludzi mówiących po ukraińsku w obozach koncentracyjnych!{/b}":
                luszcz "(zamkneła 30%% ludzi mówiących po ukraińsku w obozie koncentracyjnym!)"
                luszcz "(Tak to jest to na 100%%.)"

                luszcz "Ekheem"
                luszcz "Musimy zamknąć 30%% ludzi mówiących po ukraińsku w obozach koncentracyjnych!"

                nawrocki "HELL YEAH!"
                nawrocki "Podobają mi się ci Japończycy!"

                tusk "Ehhh, skoro tak ładnie proszą to kim jestem, by im odmówić"
                tusk "Dajesz kolejne!"

                luszcz "..."
        
        luszcz "({font=fonts/NotoSansJP-VariableFont_wght.ttf}ポーランドはロリの輸出を増やすだろう。{/font})"
        luszcz "(Tu jest trochę lepiej, bo są, aż 3 słówka z rozmówek!)"
        luszcz "({font=fonts/NotoSansJP-VariableFont_wght.ttf}輸{/font} oznacza stracić, {font=fonts/NotoSansJP-VariableFont_wght.ttf}出{/font} oznacza na zewnatrz, a {font=fonts/NotoSansJP-VariableFont_wght.ttf}増{/font} oznacza zwiększyć.)"
        luszcz "(Tylko, że 2 pierwsze tworzą jedno słowo które zapewne oznacza...)"

        menu:
            "{b}dokonać egzekucji!{/b}":
                luszcz "(dokonać egzekucji!)"
                luszcz "(Co sprawia, że całe zdanie znaczy...)"
                menu:
                    "{b}Polska musi zwiekszyć ilość egzekucji chińczyków!{/b}":
                        luszcz "Polska musi zwiekszyć ilość egzekucji chińczyków!"

                        tusk "Spoko, da się zrobić"

                        nawrocki "Nie robią kebabów więc mogą wypierdalać!"

                        luszcz "..."

                    "{b}Polska musi zwiekszyć ilość egzekucji niemców!{/b}":
                        $ traktat += 1
                        luszcz "Polska musi zwiekszyć ilość egzekucji niemców!"

                        tusk "Nie ma opcji! Swoich nie tykamy!"

                        nawrocki "Donek, ale skoro Japończycy nas o to proszą..."

                        tusk "Nie ma opcji! Po moim trupie!"

                        nawrocki "..."

                        luszcz "..."

            "{b}eksport!{/b}":
                luszcz "(eksport!)"
                luszcz "(Co sprawia, że całe zdanie znaczy...)"
                menu:
                    "{b}Polska musi zwiekszyć eksport loli!{/b}":
                        $ traktat += 1
                        luszcz "Polska musi zwiekszyć eksport loli!"

                        nawrocki "Loli!? Nie da rady!"
                        nawrocki "Trump mnie ostatnio poprosił o dostawę, bo nową wyspę zakładają."
                        nawrocki "Więcej loli nie wyrobimy...."

                        luszcz "..."

                    "{b}Polska musi zwiekszyć eksport buraków cukrowych!{/b}":
                        luszcz "Polska musi zwiekszyć eksport buraków cukrowych!"

                        tusk "HELL YEAH! Jebać buraki cukrowe!"

                        nawrocki "Real, kto lubi w ogóle to gówno!"

                        luszcz "..."

            "{b}przegrać!{/b}":
                luszcz "(przegrać!)"
                luszcz "(Co sprawia, że całe zdanie znaczy...)"
                menu:
                    "{b}Polska musi częściej przegrywać z Japonią w piłkę nożną!{/b}":
                        luszcz "Polska musi częściej przegrywać z Japonią w piłkę nożną!"

                        nawrocki "Nie musieli tego pisać w traktacie, my z wszystkimi przegrywamy..."

                        tusk "Prawda, ten punkt to żaden problem..."

                        luszcz "..."

                    "{b}Polska musi częściej przegrywać z Japonią w siatkówkę!{/b}":
                        $ traktat += 1
                        luszcz "Polska musi częściej przegrywać z Japonią w siatkówkę!"

                        tusk "Nie ma opcji! W tym jednym sporcie jesteśmy dobrzy to niech nam go zostawią!"

                        nawrocki "Wara od polskiej siatkówki!"

                        luszcz "..."
            
        luszcz "(Dobra, ostatni punkt został!)"
        luszcz "({font=fonts/NotoSansJP-VariableFont_wght.ttf}Braunが日本に来る{/font})"
        luszcz "(Chwila co tu robi Braun? WTF)"
        luszcz "(Muszę to pilnie przetłumaczyć!)"
        luszcz "({font=fonts/NotoSansJP-VariableFont_wght.ttf}日{/font} oznacza słońce, {font=fonts/NotoSansJP-VariableFont_wght.ttf}本{/font} oznacza siedzibę, a {font=fonts/NotoSansJP-VariableFont_wght.ttf}来{/font} oznacza przybyć.)"
        luszcz "(Braun przybędzie do siedziby słońca?)"
        luszcz "(Czym jest siedziba słońca!)"

        menu:
            "{b}kosmos!{/b}":
                luszcz "(kosmos!)"

                luszcz "Według ostateniego zapisu Braun musi zostać wysłany w kosmos!"

                tusk "W kosmos? Może być ciężko z naszym programem kosmicznym..."
                tusk "I czemu akurat Braun?"

                nawrocki "Nie marudź tyle, damy rade!"
                nawrocki "POLAND CAN INTO SPACE!"
                nawrocki "chyba"

                tusk "Ehhh, to da się ogarnąć..."

                luszcz "..."

            "{b}żarówka!{/b}":
                luszcz "(żarówka!)"

                luszcz "Według ostateniego zapisu Braun musi przybyć do żarówki!"

                nawrocki "Jakiej kurwa ŻARÓWKI?"

                tusk "I czemu niby Braun?"

                luszcz "Nie zabijajcie posłańca, ja tylko mówię co tu pisze!"

                tusk "Ehhh, coś się chyba z tym da ogarnąć..."

                luszcz "..."

            "{b}Japonia!{/b}":
                $ traktat += 1
                $ eksmisja += 1
                luszcz "(Japonia!)"

                luszcz "Według ostateniego zapisu Braun musi przybyć do Japonii!"

                nawrocki "Nie ma opcji! Skarbów narodowych się nie eksportuje!"

                tusk "Dokładnie tak! Braun tylko dla polaków!"

                luszcz "..."

        $ timer += 15

        if traktat == 0:
            tusk "Dobra, skoro to wszystko to chyba nie ma żadnego problemu i można to podpisać"

            nawrocki "Zgadzam się, zróbmy to dla dobra polski!"

            "{i}*Tusk i Nawrocki podpisują traktat*{/i}"

            if crac == 0:
                tusk "Dziękuję Ci za pomoc młody człowieku!"
                tusk "Masz tu portfel w ramach podziękowania."

                $ money += 1
                "{i}*1 Portfel został dodany do ekwipunku*{/i}"

                luszcz "Dziękuję panie premierze"
                luszcz "Niech moc będzie z tobą!"

            else:
                tusk "Dobra Karol ty idź zanieść traktat Ambasadorowi, a ja porozmawiam sobie z naszym wspaniałym tłumaczem"

                nawrocki "..."
                nawrocki "Skoro, tak chcesz..."
                hide nawrocki 
                show luszcz bal at slightleft 
                show tusk neutral at slightright

                if negocjator == 1:
                    tusk "To tak jak ustalaliśmy masz tu 2 portfele i spadaj!"

                    $ money += 2
                    "{i}*2 Portfel został dodany do ekwipunku*{/i}"
                
                else:
                    tusk "To tak jak ustalaliśmy masz tu 1 portfel i spadaj!"

                    $ money += 1
                    "{i}*1 Portfel został dodany do ekwipunku*{/i}"
                
                menu: 
                    "{b}Powiedz, że chcesz więcej{/b}":
                        luszcz "chcem wiencej"
                        if smolensklil == 1:
                            tusk "Odejdź zanim cię stłu...!"

                            luszcz "Co robił Pan 10 kwietnia 2010 roku?"

                            tusk "Emmmm, nic niezwykłego"

                            luszcz "Panie Tusku ja wiem"
                            luszcz "To Pan zasadził niewidzialne brzozy, w które uderzył Tupolew!"

                            tusk "Jezus maria"
                            tusk "ciszej, ciszej!"
                            tusk "Masz!"

                            $ money += 5
                            "{i}*do ekwipunku zostało dodane 5 portfeli*{/i}"

                            tusk "I spadaj z tąd w tej chwili!"

                            luszcz "Interesy z Panem Premierem to czysta przyjemność!"
                        
                        else:
                            tusk "A w łeb chcesz?"
                            tusk "Nic już więcej nie dostaniesz, możesz spływać!"

                            luszcz "..."
                            luszcz "Bleeee..."
                    
                    "{b}Oddejdź{/b}":
                        luszcz "Interesy z Panem Premierem to czysta przyjemność!"
        else:
            if traktat == 1:
                $ eksmisja += 1
                nawrocki "W każdym razie nie możemy tego podpisać z takimi rzeczami jakie się tu znajdują!"

                tusk "Oj Karolu, Karolu już nie przesadzaj"
                tusk "Dyplomacja to sztuka konpromisów"
                tusk "My coś dajemy od siebie, a w zamian... a w zamian..."
                tusk "Napewno coś dostaniemy!"

                nawrocki "..."
                nawrocki "No dobrze, zgadzam się, zróbię to dla dobra polski!"

                tusk "No i klasa!"

                "{i}*Tusk i Nawrocki podpisują traktat*{/i}"

                if crac == 0:
                    tusk "Dziękuję Ci za pomoc młody człowieku!"
                    tusk "Masz tu portfel w ramach podziękowania."

                    $ money += 1
                    "{i}*1 Portfel został dodany do ekwipunku*{/i}"

                    luszcz "Dziękuję panie premierze"
                    luszcz "Niech moc będzie z tobą!"

                else:
                    tusk "Dobra Karol ty idź zanieść traktat Ambasadorowi, a ja porozmawiam sobie z naszym wspaniałym tłumaczem"

                    nawrocki "..."
                    nawrocki "Skoro, tak chcesz..."
                    hide nawrocki 
                    show luszcz bal at slightleft 
                    show tusk neutral at slightright

                    if negocjator == 1:
                        tusk "To tak jak ustalaliśmy masz tu 2 portfele i spadaj!"

                        $ money += 2
                        "{i}*2 Portfel został dodany do ekwipunku*{/i}"
                    
                    else:
                        tusk "To tak jak ustalaliśmy masz tu 1 portfel i spadaj!"

                        $ money += 1
                        "{i}*1 Portfel został dodany do ekwipunku*{/i}"
                    
                    menu: 
                        "{b}Powiedz, że chcesz więcej{/b}":
                            luszcz "chcem wiencej"
                            if smolensklil == 1:
                                tusk "Odejdź zanim cię stłu...!"

                                luszcz "Co robił Pan 10 kwietnia 2010 roku?"

                                tusk "Emmmm, nic niezwykłego"

                                luszcz "Panie Tusku ja wiem"
                                luszcz "To Pan zasadził niewidzialne brzozy, w które uderzył Tupolew!"

                                tusk "Jezus maria"
                                tusk "ciszej, ciszej!"
                                tusk "Masz!"

                                $ money += 5
                                "{i}*do ekwipunku zostało dodane 5 portfeli*{/i}"

                                tusk "I spadaj z tąd w tej chwili!"

                                luszcz "Interesy z Panem Premierem to czysta przyjemność!"
                            
                            else:
                                tusk "A w łeb chcesz?"
                                tusk "Nic już więcej nie dostaniesz, możesz spływać!"

                                luszcz "..."
                                luszcz "Bleeee..."
                        
                        "{b}Oddejdź{/b}":
                            luszcz "Interesy z Panem Premierem to czysta przyjemność!"

            else:
                if traktat == 2:
                    tusk "Co to za beznadziejny traktat dostaliśmy!?"
                    tusk "Ja tego nie podpiszę!"

                    nawrocki "Ja również!"

                    tusk "Chodź Karol, idziemy wynegocjować inny, bo ten jest do dupy"

                    nawrocki "Racja!"

                    if crac == 0:
                        hide tusk 
                        hide nawrocki

                        luszcz "..."
                        luszcz "Ehhh, i tak się kończy harowanie bez umowy o prace..."

                    else:
                        luszcz "Panie Premierze, ale pan obiecał mi zapłatę!"

                        tusk "A no coś było!"

                        tusk "Masz tu portfel, a my idziemy!"

                        $ money += 1
                        "{i}*1 Portfel został dodany do ekwipunku*{/i}"

                        if negocjator == 1:
                            luszcz "Ale miały być..."

                            hide tusk 
                            hide nawrocki 

                            luszcz "...dwa"
                            luszcz "..."
                            luszcz "siara"
                        
                        else:
                            hide tusk 
                            hide nawrocki 
                            luszcz "..."
                            luszcz "praca, praca"

                else:
                    tusk "Skandal!"

                    nawrocki "Skandal!"

                    tusk "Ten azjata zrobił pośmiewisko z narodu polskiego!"
                    tusk "Tak się nie godzi! Panowie wychodzimy!"

                    nawrocki "Wychodzimy!"

                    if crac == 0:
                        hide tusk 
                        hide nawrocki

                        luszcz "..."
                        luszcz "Ja nigdzie nie idę..."
                    
                    else:
                        luszcz "Ale pan mi jest winny pieniądze..."

                        tusk "Huj w pieniądze, to sprawa wagi państwowej!"
                        tusk "Nie ma czasu do stracenia!"

                        hide tusk 
                        hide nawrocki

                        luszcz "..."
                        luszcz "zostałem oscamowany..."

        scene bg black with fade
        scene bg bal7 with fade
        play music "audio/music/bal.mp3"
        $ renpy.music.set_volume(0.75, delay=0.3)
        show luszcz bal at center

        ""

        if timer == 9960:
            nikt "Ej, ty tutaj?"
            
            luszcz "..?"

            show luszcz bal at left
            show marian neutral at center
            show michal neutral at right

            marian "Widziałeś może gdzieś Gerwazego?"

            luszcz "Kim jest kurwa Gerwazy!?"

            michal "Nasz ziomek, zgubił się czy coś"

            show marian neutral right

            marian "Nie zgubił się tylko nagle wpadł w szał i zaczął uciekać!"

            michal "Yhy, yhy"

            marian "Grrrr, zabiję cię kiedyś!"

            show marian neutral

            marian "To widziałeś go gdzieś?"

            if gerwazy1 == 1:
                $ angelina1 = 1
                $ gerwazy1 = 2
                
                luszcz "Eee, nie nie widzia....."
                luszcz "Choć teraz jak myślę to pamiętam, że ktoś schodził do piwnicy"
                luszcz "Może to był on..."

                marian "Piwnicy!? Trochę dziwnę, ale nie zaszkodzi sprawdzić!"
                marian "Ruszaj się Michałek, mamy piwnicę do przeczesania!"

                michal "Nara"

                hide michal
                hide marian
                show luszcz bal at center

                luszcz "..."
                luszcz "ciekawe co się stało z ich kolegą..."

            else:
                $ angelina1 = 2

                luszcz "Eeee sory ziomuś, ale nie."

                marian "Ahhh nic nie szkodzi..."
                marian "Ale jeśli go spotkasz to nam powiedz o tym"

                luszcz "Dobrze, przekażę"

                marian "No to my spadamy, ruszaj się Michałek!"

                michal "Nara"

                hide michal
                hide marian
                show luszcz bal at center

                luszcz "..."
                luszcz "ciekawe co się stało z ich kolegą..."


        if timer == 9960 and eminem_sojusznik == 1:
            cid "Łuszczu! Łuszczu!"

            show eminem neutral at slightright
            show luszcz bal at slightleft
            cid "Łuszczu jest turniej!"

            luszcz "turniej?"
            luszcz "jaki turniej?"

            cid "Turniej rycerski!"
            cid "Na dziedzincu będą walki!"

            luszcz "Fajnie"
            luszcz "Bierzesz udział?"

            cid "Chciałbym, ale nie mogę się ujawniać z moją potęgą"

            luszcz "A gdybyś był pod przykrywką?"

            cid "Mysłałem o tym"
            cid "ale moja BRAKUJĄCA RĘKA za bardzo zdradza kim jestem!"

            luszcz "..."
            luszcz "sory"

            cid "..."
            cid "Już wiem!"
            cid "W ramach zadośćuczynienia ty możesz wziąć udział zamiast mnie!"

            luszcz "Emmm po co?"
            
            cid "Bo to fajne jest"
            cid "ekscytujące"

            cid "no zobaczysz no będzie bomba!"

            luszcz "Emmm no nie wiem"
            luszcz "jeszcze zobaczę"

            cid "Dobra to jak coś to czekam na dziedzińcu!"

            hide eminem
            show luszcz bal at center

            luszcz "skibidi gyat"

        luszcz "..."
        jump bal3



    tata "O synu jesteś!"
    tata "Potrzebuję Cię na chwilę"

    luszcz "EHHHH, a muszę z tobą iść?"

    tata "TAK!"
    tata "Mam dla Ciebie zadanie bojowe!"
    tata "Czekam w sali konferencyjnej"
    tata "Nie zawiedź mnie!"

    hide tata 

    luszcz "kupa, siki, mocz"
    luszcz "Tu jest w ogóle taka sala?"
    luszcz "Ehhhh, sraka"

    label btask4:
        # Debata Oxfordzka
        $ btask4 = 1
        stop music
        scene bg black with fade
        scene bg bal9 with fade
        $ timer += 15
        play music "audio/music/bal.mp3"
        $ renpy.music.set_volume(0.25, delay=0.3)
        
        show luszcz bal zorder 12 at left

        luszcz "To chyba tutaj..."

        show tata neutral at slightright

        tata "O synu jesteś!"
        tata "Przygotuj się, zaraz się zacznie!"

        luszcz "Co się zacznie?"

        tata "No debata oxfordzka!"
        tata "Jesteśmy drużyną opozycji jakby co"
        tata "A i jest nas tylko 3 więc harujesz na dwie zmiany"

        nikt "Proszę o zajęcie miejsc, zaraz zaczynamy debatę!"

        tata "Awwww shit to już!"
        tata "Dobra siadaj i spróbuj się dostosować do mnie i Pana Burmistrza"

        if burmistrz_social_link > 0:
            luszcz "Burmistrz jest w naszej drużynie!?"

            tata "przykro mi"
            tata "tak wyszło"

            luszcz "..."
        
        else:
            luszcz "muszę?"

            tata "TAK!"

            luszcz "..."

        nikt "Zaczynamy!"

        hide luszcz 
        hide tata 
        show maciak neutral at center

        mac "Товарищи, мы собрались сегодня, чтобы..."
        mac "Oj sorki zapomniałem się troszke"
        mac "Za dużo hoia z Kałachem"

        show kalach neutral at right

        kalach "Ej, ej, ej prosze mnie nie pomawiać!"
        kalach "To ty zawsze przychodziłeś do mnie do pokoju i mówiłeś..."
        kalach "...“Kałach, kałach, zagrajmy na czerwonym seszele i fioletowym nauru na Modern Day'u!”"

        show putin neutral at left
        putin "Tak było, tym razem Kałach nie zmyśla"

        mac "Aghhh, cichość poproszę!"
        mac "Jesteśmy podczas debaty oksfordzkiej!"

        kalach "..."
        putin "..."

        mac "No, więc kontynuujmy!"
        mac "Towarzysze! Zebraliśmy się tutaj, aby przeprowadzić debatę oxfordzką na temat przyszłości polski!"
        mac "Temat dokładnie brzmi “Sen o Polsce czy sąd nad Polską?”"

        luszcz "Emmmm, a to nie powinno być tak, że temat jest tezą, a nie pytaniem?"

        mac "Cicho bądź, ja tu mówię!"

        mac "..."
        mac "No więc z racji braku zasobów ludzkich, ja oraz panowie po mojej lewej i prawej będziemy zarówno prowadzącymi debatę jak i sędziami"

        kalach "Witam szanownych towarzyszy!"

        putin "Również witam!"

        mac "Niestety braki w zasobach ludzkich sięgneły również klasy pracującej, dlatego jest was tylko po trzech w drużynach i ktoś będzie miał dwie role"
        mac "No cóż, niestety nic z tym nie zrobimy, więc przejdźmy do przedstawiania drużyn!"

        hide putin 
        hide kalach

        mac "Drużyne propozycji pokieruje Pan Mcłowicz!"

        show mclowicz neutral at right
        mclowicz "Witam Państwa!"
        hide mclowicz 
        mac "A drużyne opozycji pokieruje Pan Burmistrz!"

        show burmistrz neutral right at left
        burmistrz "Witam wszystkich serdecznie!"

        tata "..."
        luszcz "..."

        hide burmistrz
        mac "A więc zacznijmy debatę od mówcy pierwszego drużyny propozycji!"
        
        hide maciak 
        show mclowicz neutral at center
        mclowicz "Emghhhem, zatem Szanowny Panie Marszałku, drużyno opozycji, droga publiczności!"
        mclowicz "My jako drużyna propozycji uważamy, iż Polska powinna być jak gulasz"
        mclowicz "Gulasz jest potrawą, która łączy w sobie wiele składników, które razem tworzą coś wyjątkowego"
        mclowicz "Tak jak Austro-Węgry pod panowaniem Franciszka Józefa, które łączyły w sobie wiele narodów i kultur"
        mclowicz "Dlatego w naszych przemowach będziemy przekonywać do koncepcji odtworzenia Austro-Węgier i zreinkarnowania Franciszka Józefa!"
        mclowicz "Dziękuję bardzo za uwagę."

        hide mclowicz 
        show maciak neutral at center

        mac "Dziękuję bardzo za przemowę, teraz czas na drużyne opozycji!"

        hide maciak  
        show burmistrz neutral right at center 
        burmistrz "Dziękuję bardzo, Szanowny Panie Marszałku, drużyno propozycji, droga publiczności!"
        burmistrz "My jako drużyna opozycji fundamentalnie odrzucamy koncepcje odtworzenia Austro-Węgier i zreinkarnowania Franciszka Józefa!"
        burmistrz "Uważamy, iż Polaką wcale nie żyło się tak dobrze w Austro-Węgrach!"
        burmistrz "Była bieda i głód, a Polacy byli traktowani jak obywatele drugiej kategorii!"
        burmistrz "Jednakże nie będziemy tylko krytykować, ale również przedstawimy naszą koncepcje na przyszłość Polski!"
        burmistrz "Czy wiecie państwo w jakim kraju jeszcze żaden polak nie narzekał jak mu się żyje?"
        burmistrz "Otóż to! W Republice Rzymskiej!"
        burmistrz "Dlatego w naszych przemowach będziemy przekonywać do koncepcji przekształcenia Polski w Republicę Rzymską!"
        burmistrz "All Hail Republic!"
        burmistrz "A po za tym, uważam że Kartagina musi zostać zniszczona"

        hide burmistrz
        show maciak neutral at center 
        $ timer += 15
        mac "Dziękuję bardzo pierwszym mówcą obu drużyn za przemowę!" 
        mac "Teraz przejdziemy do drugiego mówcy drużyny propozycji"

        hide maciak 
        show turek neutral at center

        turek "Dziękuję za głos, Szanowny Panie Marszałku, drużyno opozycji, droga publiczności!"
        turek "Austro-Węgry to było coś więcej niż państwo"
        turek "To była idea!"
        turek "Idea utworzenia państwa, w którzym wszyscy są mile widziani!"
        turek "W którym narodowość nie ma znaczenia!"
        turek "I czy nie takim państwem powinna stać się polska?"
        turek "Czy to nie jest piękne?"

        luszcz "(Jezus maria, co on pierdoli?)"
        luszcz "(Może powinienem mu przeszkodzić...)"

        menu: 
            "{b}Czy podnieść rękę?{/b}"
            
            "{b}Tak{/b}":
                mac "Tak Łuszczu?"
                show luszcz bal at slightleft
                show turek neutral at slightright
                luszcz "Emmm, przepraszam, ale..."

                menu:
                    "{b}Co z horymi dziećmi?{/b}":
                        $ maciakp += 1
                        luszcz "Co z horymi dziećmi? Czy one też będą mile widziane w Austro-Węgrzech?"

                        turek "smaczne"

                        luszcz "..?"
                        luszcz "..."
                        luszcz "..!"
                        luszcz "Okrótność!"

                        "{i}Zauważyłeś uznanie w oczach Macieja Maciaka{/i}"

                    "{b}Co z niepełnosprawnymi?{/b}":
                        $ kalachp += 1
                        luszcz "Co z niepełnosprawnymi? Czy oni też będą mile widziani?"

                        turek "Emmmm, zależy jacy, bo jak upośledzeni to bardzo chętnie przyjmiemy ich do wojska, ale jeśli np. chodzą o kulach, albo nie daj allah, nie mają nóg i jeżdżą na wózku inwalidzkim to niestety, ale nie ma takiej opcji!"

                        luszcz "Skandal!"

                        "{i}Zauważyłeś uznanie w oczach Klejnotu Wołgi{/i}"

                    "{b}Co z murzynami?{/b}":
                        luszcz "Co z murzynami? Czy oni też będą mile widziani?"

                        turek "Nie, nie murzyni mają wypierdalać!"
                        turek "Nasze Austro-Węgry będą czyste, bez murzynów!"

                        luszcz "Dziękuję to chciałem usłyszeć."

                        "{i}Nikt z rzyri nie zaaragował na to pytanie...{/i}"

                    "{b}Co ze zbrodniarzami wojennymi?{/b}":
                        $ putinp += 1
                        luszcz "Co ze zbrodniarzami wojennymi? Czy oni też będą mile widziani?"

                        turek "Niestety, ale nie planujemy rozbudowy ASP więc raczej nie..."

                        luszcz "Skandal!"

                        "{i}Zauważyłeś uznanie w oczach Władimir Władimirowicz Putin{/i}"
                
                hide luszcz bal
                show turek neutral at center
                turek "eghemm, wracając..."
            
            "{b}Nie{/b}":
                luszcz "(Lepiej się nie wychylać...)"
    
        turek "Czy wiecie, że nawet raz tam kiedyś na pół roku premierem Austro-Węgier został Polak?"
        turek "Czy to nie jest cudowne!?"
        turek "Przecież teraz rządzą wami tylko rosyjscy i niemieccy agenci pod przykrywką"
        turek "A w takich Austro-węgrzech nie będą się musieli z tym ukrywać!"
        turek "Zróbcie coś dobrego dla nich i wybierzcie Austro-Węgry!"
        turek "Dziękuję."

        hide turek 
        show maciak neutral at center 
        mac "Emmm, dziękujemy za tą przemowe i poprosimy teraz mówce drugiego drużyny opozycji"

        tata "Dajesz synek, wierzę w Ciebie!"
        
        hide maciak 
        show luszcz bal at center
        luszcz "Emmmm, eeeee"
        luszcz "Witam eee wszystkich?"
        luszcz "Jako drugi mówca eee drużyny opozycji przedstawię teraz nasze argumenty za utworzeniem Republiki Rzymskiej."
        
        menu: 
            "{b}Po pierwsze Republika Rzymska...{/b}"

            "{b}...ma funkcję dyktatora{/b}":
                $ putinp += 1
                luszcz "Po pierwsze Republika Rzymska ma funkcję dyktatora"
                luszcz "Na pierwszy rzut oka może się wydawać, że to nie jest nic dobrego"
                luszcz "Ale co jeśli ktoś od małego chciał zostać dyktatorem!?"
                luszcz "Co z takimi ludźmi!?"
                luszcz "Czy mamy im prawnie zabronić dążenia do tego celu!?"
                luszcz "NIE!"
                luszcz "Państwo powinno wspierać swoich obywateli w dążeniu do ich życiowych celów!"
                luszcz "Dlatego Polska powinna się przekształcić w Republikę Rzymską, aby stać się bardziej inkluzywna!"
                luszcz "A po drugie!" 
                luszcz "A pod drugie! To eeee zapomniałem"
                luszcz "Dziękuję za uwagę czy coś"

                hide luszcz

                "{i}Zauważyłeś uznanie w oczach Władimir Władimirowicz Putin{/i}"
            
            "{b}...to gwarancja dobrobytu i pokoju{/b}":
                $ maciakp += 1
                luszcz "Po pierwsze Republika Rzymska to gwarancja dobrobytu i pokoju"
                luszcz "W Republice Rzymskiej dzięki reformie braci Grakhów każdy będzie miał własne pole i chatke z gówna"
                luszcz "A dzięki reformie Gajusza Mariusza będziemy mieć silną armie i będzie panował pokój!"

                burmistrz "Emmm, actually 🤓 to reforma Gajusza Mariusza..."

                luszcz "ZAMKNIJ SIĘ!"

                burmistrz "..."

                luszcz "A po drugie!" 
                luszcz "A pod drugie! To eeee zapomniałem"
                luszcz "Dziękuję za uwagę czy coś"

                hide luszcz

                "{i}Zauważyłeś uznanie w oczach Macieja Maciaka{/i}"
            
            "{b}...była pro-LGBT{/b}":
                $ kalachp += 1
                luszcz "Po pierwsze Republika Rzymska była pro-LGBT"
                luszcz "I say gex to było coś normalnego, a nawet dla niektórych troche cool"
                luszcz "Co było mega postępowe i co powinniśmy stosować również teraz"
                luszcz "Dlatego Polska powinna się przekształcić w Republikę Rzymską, aby stać się bardziej inkluzywna!"
                luszcz "A po drugie!" 
                luszcz "A pod drugie! To eeee zapomniałem"
                luszcz "Dziękuję za uwagę czy coś"

                hide luszcz

                "{i}Zauważyłeś uznanie w oczach rapera Ice Wollowkam{/i}"
            
            "{b}...szanowała konwencje Genewską{/b}":
                luszcz "Po pierwsze Republika Rzymska szanowała konwencje Genewską"
                luszcz "I naprzykład nie używała gazów bojowych ani min przeciwpiechotnych"
                luszcz "I choć czasami zdarzało się jej łamanie po przez wymordowywanie całych plemion łącznie z kobietami i dziećmi to z założenia nie łamali jej"
                luszcz "I tak właśnie powinniśmy postępować"
                luszcz "Dlatego Polska powinna się przekształcić w Republikę Rzymską, aby stać się bardziej cywilizowana!"
                luszcz "A po drugie!" 
                luszcz "A pod drugie! To eeee zapomniałem"
                luszcz "Dziękuję za uwagę czy coś"

                hide luszcz

                "{i}Nikt z rzyri nie zaaragował na twoją wypowiedź...{/i}"
        
        show maciak neutral at center 
        $ timer += 15
        mac "Dziękuję bardzo mówcy drugiemu drużyny opozycji"
        mac "Teraz przejdziemy do mówcy trzeciego drużyny propozycji"

        if crac == 1:
            "{i}...{/i}"
            "{i}...{/i}"
            "{i}...{/i}"
            mac "emmmm haloooo, czy jest z nami w tym pokoju trzeci mówca drużyny propozycji?"

            "{i}...{/i}"

            mac "Ej kapitan co z nim?"

            show mclowicz neutral at slightright
            show maciak neutral at slightleft

            mclowicz "Emmm, nie wiem mówił, że będzie..."

            mac "Jeśli zaraz się nie zjawi..!"

            nikt "Jestem! Już jestem!"

            hide mclowicz 
            show krystian neutral at slightright
            krystian "Przepraszam za spóźnienie, ale strasznie zachlałem i mi się godzinki poomyliły!"

            show putin neutral at left

            putin "Dobre picie nie jest złe"

            mac "Dobra zaczynaj, bo mamy harmonogram!"

            hide maciak 
            hide putin 
            show krystian neutral at center
            krystian "Eghhh, emmm no więc tak"
        
        else:
            hide maciak 
            show krystian neutral at center

            krystian "Eghhh, emmm no więc tak"

        krystian "Nie za bardzo wiem o czym gadała drużyna opozycji, więc ciężko mi się do tego odnieść..."
        krystian "Ale wiem jakiej jednej rzeczy oni nie wymienili w swojej koncepcji, a mianowicie..."
        krystian "Wisły!"
        krystian "Nic nie mówili o Wisełce, bo w Republice Rzymskiej jej nie było!"
        krystian "W przeciwieństwie do Austro-Węgier, gdzie ten klub powstał i osiągał pierwsze sukcesy!"
        krystian "Dlatego mili państwo proszę was o głosowanie na Austro-Węgry zamiast na tą przebrzydłą Republike Rzymską!"
        krystian "Dziękuję."
        burmistrz "Kurcze dobry był..."
        burmistrz "musisz się teraz postarać tato łuszcza"

        hide krystian
        show maciak neutral at center 

        mac "Dziękuję za tą przemowę trzeciego mówcy drużyny propozycji i proszę o przemowę jego odpowiednika w drużynie opozycji."

        hide maciak 
        show tata neutral at center

        tata "Dziękuję bardzo za głos Panie Marszałku"
        tata "Jako trzeci mówca drużyny opozycji chciałbym zdementować podaną wcześniej fałszywą informację, a jako, by wszystkie narody były równe w Austro-Węgrach."
        tata "Jest to często powtarzany mit, który powstał w wyniku tego, iż Polacy po reformach w monarchii Habsburgów zostali awansowani z narodu uciskanego do narodu uciskającego!"
        tata "Możecie zapytać, kogo niby uciskaliśmy w tym czasie?"
        tata "Na co prostą odpowiedzią są Ukraińcy!"
        tata "Polacy po reformach przejeli administracje w Galicji i tak jak kiedyś Austriacy uciskali nas tak my zaczęliśmy uciskać Ukraińców!"
        tata "Dlatego mam nadzieję, że udało mi się przekonać was do tego, iż Austro-Węgry wcale nie były tak dobre!"
        tata "Dziękuję."

        hide tata

        "{i}Zauważyłeś zdegustowanie na twarzach rzyri{/i}"

        show maciak neutral at center 

        mac "Dziękuję za wypowiedź. Teraz poproszę mówcę czwartego drużyny propozycji o podsumowanie stanowiska jego zespołu"
        
        show mclowicz neutral at center
        mclowicz "Szanowny Marszałku, Wysoka Izbo!"
        mclowicz "Opozycja proponuje nam Republikę Rzymską."
        mclowicz "Republikę? Z całym szacunkiem, ale czy my naprawdę chcemy zamienić Warszawę na Rzym, skoro możemy mieć Wiedeń?"
        mclowicz "Szanowni państwo, Polska nie potrzebuje kolejnego senatu pełnego ludzi przekonanych o własnej wielkości. Polska potrzebuje cesarza!"
        mclowicz "Potrzebujemy Korony, potrzebujemy dualizmu, potrzebujemy porządnego sznycla i wspólnej przyszłości od Krakowa po Budapeszt!"
        mclowicz "Nie cofajmy się do starożytności. Idźmy naprzód, ku monarchii habsburskiej!"
        mclowicz "Niech żyją Austro-Węgry!"
        mclowicz "Dziękuję."

        hide mclowicz 
        show maciak neutral at center 

        mac "Dziękuję i poproszę teraz ostatniego mówcę drużyny opozycji!"

        tata "Dajesz synek, wierzę w Ciebie!"

        hide maciak 
        show luszcz bal at center
        luszcz "Emmmm, no więc drodzy państwo"

        luszcz "Koncepcją na polskę jaką powinniśmy wybrać jest koncepcja Republiki Rzymskiej, ponieważ jest to koncepcja..."

        menu:
            "{b}imperialistyczna{/b}":
                $ putinp += 1
                luszcz "imperialistyczna!"
                luszcz "A wszyscy przecież kochamy imperializm czyż nie?"
                luszcz "Dlatego Polska powinna tak jak Republika Rzymska i podbijać inne narody, aby wykorzystać ich ziemie i ich “ucywilizować”!"
                luszcz "Dziękuję bardzo."

                hide luszcz

                "{i}Zauważyłeś uznanie w oczach Władimir Władimirowicz Putin{/i}"

            "{b}demokratyczna{/b}":
                luszcz "demokratyczna!"
                luszcz "A demokracja jest najważniejsza w państwie!"
                luszcz "Dlatego powinniśmy ją wprowadzić na wzór Republiki Rzymskiej tak, aby wszyscy byli równi, ale bogatsi byli równiejsi!"
                luszcz "Dziękuję bardzo."

                hide luszcz

                "{i}Nikt z rzyri nie zaaragował na twoją wypowiedź...{/i}"

            "{b}militarna{/b}":
                $ kalachp += 1
                luszcz "militarna!"
                luszcz "Rzym nie zbudował swojej potęgi na siedzeniu w senacie i piciu wina!"
                luszcz "Zbudował ją na legionach, dyscyplinie i wielkich strategach, których przenikliwy sposób dowodzenia był fundamentem potęgi państwa!"
                luszcz "I tak też powinno być dzisiaj!"
                luszcz "Dziękuję bardzo."

                hide luszcz

                "{i}Zauważyłeś uznanie w oczach Agenta Kremla{/i}"

            "{b}bezpieczna{/b}":
                $ maciakp += 1
                luszcz "bezpieczna!"
                luszcz "Republika Rzymska w swoim centrum była niezwykle bezpieczna i jakiekolwiek konflikty były rzadkością!"
                luszcz "Oczywiście do momentu jak przyszedł Sulla, który był debilem i wszystko zniszczył..."
                luszcz "No, ALE po za tym było bezpiecznie i tak samo powinno być teraz!"
                luszcz "Dziękuję bardzo."

                hide luszcz

                "{i}Zauważyłeś uznanie w oczach Macieja Maciaka{/i}"
        
        $ timer += 15
        show maciak neutral at center 
        mac "Dziękuję bardzo wszystkim uczestniką debaty."
        mac "Teraz my jako rzyri będziemy potrzebowali 5 minut na konsultacje i ogłosimy kto zwyciężył!"

        hide maciak neutral
        show luszcz bal at center
        luszcz "(Oby nam dobrze poszło...)"

        show luszcz bal at slighleft
        show tata neutral at slightright

        tata "Będzie dobrze synu, świetnie się spisałeś!"
        tata "Jestem z Ciebie dumny!"

        luszcz "Dzięki tate..."

        show burmistrz neutral at center
        show luszcz bal at left
        show tata neutral at right

        burmistrz "No świetnie się spisaliście obaj!"

        if burmistrz_social_link == 10:
            luszcz "Spierdalaj"

            burmistrz "ooo, bo no ten no..."
            burmistrz "Ave"

            hide burmistrz
            show luszcz bal at slighleft
            show tata neutral at slightright

            tata "..."
            luszcz "..."

        else:
            tata "Ta super..."

            burmistrz "O i wiecie, że w Republice Rzymskiej..."

            luszcz "(Błagam tylko nie to...)"

        mac "Ekhhem, proszę o uwagę"
        hide luszcz
        hide tata
        show maciak neutral at center 

        mac "Rzyri podjeło ostateczną decyzję co do zwycięscy debaty."
        mac "I jest nia to, iż zwycięscą debaty została drużyna..."

        if maciakp > 0 and putinp > 0 or kalachp > 0 and putinp > 0 or maciakp > 0 and kalachp > 0:
            mac "Drużyna opozycji!"

            show luszcz bal at slighleft
            show tata neutral at slightright

            tata "Wygraliśmy synu! Wygraliśmy!!!"
            tata "Jestem z Ciebie taki dumny!"
            
            luszcz "..."

            tata "wiesz co? zasłużyłeś!"

            "{i}*Tata Łuszcza wyciągnął 3 portfele z kieszeni*{/i}"

            menu:
                "{b}Weź pieniądze (ostro){/i}":
                    luszcz "biorę (ostro)"

                "{b}Weź pieniądze{/i}":
                    luszcz "biorę"
                
                "{b}Weź pieniądze (łagodnie){/i}":
                    luszcz "biorę (łagodnie)"
                
                "{b}Powiedz, że nie trzeba było (ostro){/i}":
                    luszcz "nie trzeba było (ostro)"
                
                "{b}Powiedz, że nie trzeba było{/i}":
                    luszcz "nie trzeba było"
                
                "{b}Powiedz, że nie trzeba było (łagodnie){/i}":
                    luszcz "nie trzeba było (łagodnie)"
                
                "{b}Powiedz, że nie zrobiłeś tego dla tego (ostro){/i}":
                    luszcz "nie zrobiłem tego dla tego (ostro)"
                
                "{b}Powiedz, że nie zrobiłeś tego dla tego{/i}":
                    luszcz "nie zrobiłem tego dla tego"
                
                "{b}Powiedz, że nie zrobiłeś tego dla tego (łagodnie){/i}":
                    luszcz "nie zrobiłem tego dla tego (łagodnie)"
                
            $ money += 3

            "{i}*3 Portfele zostały dodane do ekwipunku*{/i}"

            tata "Och synu!!! Synu!!!"

            if maciakp == 1 and putinp == 1 and kalachp == 1:
                show putin neutral at left 
                show luszcz bal right at center
                show tata neutral at right
                putin "Ekkhem, czy mógłbym zabrać chwilkę pańskiemu synu?"

                tata "Ależ oczywiście! Proszę się mną nie przejmować"

                hide tata 
                show putin neutral at slightleft 
                show luszcz bal right at slightright

                luszcz "..."

                putin "Zainponowałeś mi młody człowieku, podobasz mi się."

                luszcz "(Gej!?!?!?!?!?)"

                putin "Nie wiem czy zauważyłeś, ale jestem prezydentem Rosyji"
                putin "A u nas brakuje tak utalentowanych ludzi jak ty."
                putin "Dlatego mam dla Ciebie propozycję..."
                putin "Nie chciałbyś może wyjechać na Erasmusa do Rosyji?"
                putin "Państwo oczywiście pokryje koszty transportu, mieszkania i wyrzywienia!"

                luszcz "WOW, Panie Prezydencie to bardzo miłe z Pana strony..."
                luszcz "Niestety teraz nie za bardzo mogę, bo jestem na misji, by ocalić Skałę..."
                luszcz "Przykro mi..."

                putin "Nic się nie stało. Głowa do góry!"
                putin "I pamiętaj, jeśli wpadniesz w jakieś tarapaty, to w Rosyji zawsze znajdziesz schronienie!"

                hide putin 
                show luszcz bal right at center

                luszcz "Wow, to było bardzo miłe..."
                luszcz "Nie spodziewałem się tego po zbrodniarzu wojennym i dyktatorze..."
            
            else:
                luszcz "(Muszę mu się jakoś wyrwać, bo to się źle skończy...)"
                luszcz "Eeee, yyy, eeee duszę się muszę na korytarz!"

                scene bg black with fade
                scene bg bal7 with fade
                play music "audio/music/bal.mp3"
                $ renpy.music.set_volume(0.75, delay=0.3)

                show luszcz bal at center

                luszcz "Kiwka, się udała tylko co teraz..." 
        
        else:
            mac "Drużyna propozycji!"

            hide maciak
            show luszcz bal at slighleft
            show tata neutral at slightright

            tata "Przegraliśmy synu! Coś ty najlepszego narobił!"
            tata "Masz kare na komputra!"

            luszcz "Ale tate..."

            tata "Żadne, ale tate! Ciesz się, że Cię z domu nie wywaliłem"

            $ tata_wybory = 10

            tata "No, a teraz idę zapijać smutki czy coś."
            tata "A i ja Cię do domu nie przywiozę, więc pójdziesz sobie na nogach"

            luszcz "Skoro idziesz chlać to i tak byś mnie nie przywiózł..."

            tata "TAKI JESTEŚ KURWA MONDRY!?!?"

            luszcz "Nie, nie sory tate już nic nie mówię..."

            tata "..."

            hide tata 
            show luszcz bal at center 

            luszcz "..."
            luszcz "Nie powiniennem był tu przychodzić..."

    label btask5:
        $ btask5 = 1
        stop music
        scene bg black with fade
        scene bg bal10 with fade
        $ timer += 15
        play music "audio/music/bal.mp3"
        $ renpy.music.set_volume(0.25, delay=0.3)

        show luszcz bal at left

        luszcz "To chyba tutaj…"

        show eminem neutral at slightright

        cid "O jesteś Łuszczu! Chodź tu do mnie szybko!"

        show luszcz bal at slightleft

        cid "Musimy cię szybko przebrać, bo turniej się zaraz zacznie!"

        luszcz "Chwila, po co mam się przebierać?"

        cid "Żeby nikt nie odkrył twojej prawdziwej potęgi głuptasku!"

        show luszcz bal_blush

        luszcz "…"

        show luszcz bal

        cid "To w co chcesz się przebrać?"
        cid "Mam strój szalonego naukowca, ziemniaka i pokojówki"

        menu:
            "{b}Co wybrać?{/b}"

            "{b}Strój szalonego naukowca{/b}":
                $ przebranie = 1

                luszcz "Emmm, najlepsze jest chyba przebranie szalonego naukowca"

                cid "Oke to zamknij oczka, a ja ci założę przebranie"

            "{b}Strój ziemniaka{/b}":
                $ przebranie = 2

                luszcz "Zawsze chciałem sprawdzić czy dobrze wizualizuje sobie jakbym wyglądał w stroju ziemniaka…"

                cid "Oke to zamknij oczka, a ja ci założę przebranie"

            "{b}Strój pokojówki{/b}":
                $ przebranie = 3

                show luszcz bal_blush

                luszcz "To nie tak, że chcę założyć strój pokojówki czy coś!"

                show luszcz bal

                luszcz "Po prostu, po prostu on gwarantuje największą anonimowość!"

                cid "…"
                cid "tsundere"

                show luszcz bal_blush
                
                luszcz "grrrr…"

                cid "Dobra, dobra nie warcz już tak tylko zamknij oczka, a ja Ci go założę"

                show luszcz bal
        
        luszcz "Trochę gejowe ale ok"

        scene bg black with fade
        $ renpy.music.set_volume(0.0, delay=0.2)

        "{i}*Przyjemną minutkę później*{/i}"

        $ ekin = 0
        $ luszcz_nic = 2
        if luszcz_klata == 2:
            $ luszcz_klata = 1
            $ klata_liczba += 1
            $ luszcz_hp -= 7
        if ring == 2:
            $ ring = 1
        if vr == 2:
            $ vr = 1
        if memy == 2:
            $ memy = 1
        if ziemia == 2:
            $ ziemia = 1
        if zloty == 2:
            $ zloty = 1
        if nogi == 2:
            $ nogi = 1
            $ luszcz_hp -= 15
        
        if luszcz_przepychaczka == 2:
            $ luszcz_min_attack -= 2
            $ luszcz_max_attack -= 2
            $ luszcz_przepychaczka = 1
            $ przepychaczka_liczba += 1
            $ gitara = 2
            $ luszcz_min_attack += 1
            $ luszcz_max_attack += 3
        
        if stop == 2:
            $ luszcz_min_attack -= 1
            $ luszcz_max_attack -= 2
            $ stop = 1
            $ gitara = 2
            $ luszcz_min_attack += 1
            $ luszcz_max_attack += 3

        if miecz_swietlny == 4:
            $ luszcz_min_attack -= 3
            $ luszcz_max_attack -= 2
            $ miecz_swietlny = 1
            $ gitara = 2
            $ luszcz_min_attack += 1
            $ luszcz_max_attack += 3
        
        if ostrza_chaosu == 4:
            $ luszcz_min_attack -= 0
            $ luszcz_max_attack -= 1
            $ ostrza_chaosu = 1
            $ gitara = 2
            $ luszcz_min_attack += 1
            $ luszcz_max_attack += 3
        
        if patyk == 4:
            $ luszcz_min_attack -= 1
            $ luszcz_max_attack -= 3
            $ patyk = 1
            $ gitara = 2
            $ luszcz_min_attack += 1
            $ luszcz_max_attack += 3
        
        if bazooka == 4:
            $ luszcz_min_attack -= 1
            $ luszcz_max_attack -= 1
            $ bazooka = 1
            $ gitara = 2
            $ luszcz_min_attack += 1
            $ luszcz_max_attack += 3
        
        if miecz3d == 4:
            $ luszcz_min_attack -= 2
            $ luszcz_max_attack -= 3
            $ miecz3d = 1
            $ gitara = 2
            $ luszcz_min_attack += 1
            $ luszcz_max_attack += 3

        cid "Okej wszystko gotowe, możesz otworzyć oczy!"

        $ renpy.music.set_volume(0.25, delay=0.2)
        scene bg bal10 with fade

        if przebranie == 1:
            show eminem neutral at slightright
            show luszcz okabe at slightleft

            luszcz "Nawet nie jest tak źle"
            luszcz "Czuję nawet jakby mój iloraz inteligencji się zwiększył!"

            cid "…"
            cid "To chyba tak nie działa, ale ok"

            luszcz "…"

        else:
            if przebranie == 2:
                show eminem neutral at slightright
                show luszcz ziemniak at slightleft

                luszcz "Wiedziałem, że będe tak wyglądał!"
                luszcz "Ohhh i ten okrąglutki brzuszek…"
                luszcz "Na żywo robi jeszcze większe wrażenie niż w wyobraźni"

                cid "…"
                cid "cieszę się, że strój przypadł ci do gustu"

            else:
                show eminem neutral at slightright
                show luszcz maid at slightleft

                luszcz "…"

                show luszcz maid_blush

                luszcz "…"
                luszcz "jak mus to mus"

                cid "…"

                show luszcz maid

        cid "anyway"
        cid "Musisz się pospieszyć, bo zaraz turniej się zacznie!"

        luszcz "A ty nie idziesz?"

        cid "Żeby zniszczyć ci przykrywkę!?"

        luszcz "Oj zapomniałem o tym…"

        cid "Ja pójdę na trybuny i postawię cały mój majątek na Ciebie, więc nie zawiedź mnie!"

        luszcz "…"

        cid "O i pamiętaj musisz wyglądać na słabego, by gdy dojdziesz do finału wszyscy byli w szoku!"

        luszcz "…"

        cid "A i ostatnie, zabrałem Ci całę uzbrojenie na wypadek, gdyby ktoś je powiązał z nami"
        cid "Powodzenia!"

        luszcz "Chwila, że co zrobiłeś!?"

        hide eminem

        luszcz "Jak ja mam walczyć bez… ehhh"
        luszcz "To chyba zemsta za renke…"
        luszcz "No nic, czas się przekonać co to dokładnie za turniej…"

        play music "audio/music/turniej.mp3"
        $ renpy.music.set_volume(1.0, delay=0.3)
        scene bg bal11 with fade

        if przebranie == 1:
            show luszcz okabe at left
        else:
            if przebranie == 2:
                show luszcz ziemniak at left
            else:
                show luszcz maid at left

        show tanya neutral right at center
        show burmistrz neutral at right

        luszcz "To chyba tutaj…"
        
        tanya "Jak to nie można zabijać!? Że jaka niby konwencja genewska!?"

        burmistrz "No wiem, mi też się nie podoba, ale bez przestrzegania jej, ambasador nie zgodziłby się na turniej"

        if tanya_znana == 1:
            luszcz "Chwila, czy to nie jest ten cały nie-halibal z którym walczyłem?"
            luszcz "Nie mogę zdradzić się, że go znam, bo będzie problem..."

        tanya "Popierdoliło ich z tym całym BHP!"

        burmistrz "Przepraszam, nic z tym nie mogę zrobić…"

        tanya "Aghhhhh…"

        show tanya neutral at center

        tanya "…"
        tanya "A ty kim kurde jesteś!?"

        luszcz "eeeeee"

        if przebranie == 1:
            luszcz "I am mad scientist!"
            luszcz "It's so cool!"
            luszcz "Sonuvabitch."

            tanya "..?"

            luszcz "..."
            luszcz1 "Jestem Szalonym Naukowcem Jaciem Czułsz!"

            tanya "Ohhh, znowu jakiś cholerny naukowiec staje na mojej drodze!?"
            
            luszcz1 "Jestem tu, aby walczyć z organizacją kontrolującą świat!"

            burmistrz "Czyli po prostu przyszłeś zapisać się na walki?"

            luszcz1 "TAK!"

            burmistrz "W takim razie zapraszam do mnie..."

            tanya "...jeśli naprawdę zamierzasz wziąć udział w turnieju to wiedz, że ode mnie forów nie dostaniesz!"

            hide tanya 

            luszcz1 "..."

            burmistrz "Ekheem, czyli przyszedłeś się zapisać na turniej „Jaciemiu Czułszu”?"

            show luszcz okabe at center

            luszcz1 "Przybyłem tu, aby walczyć z organizacją!"

            burmistrz "Czyli chcesz po prostu wziąć udział w turnieju?"

            luszcz1 "Tak! Aby zniszczyć organizacje!"

            burmistrz "Ehh zapiszę cię, ale masz być grzeczny…"

            luszcz1 "Wszystko zgodnie z planem! Mwuahhhahaha!"

            burmistrz "…"

        else:
            if przebranie == 2:
                luszcz4 "Jestem Ziemniakiem!"

                tanya "Ziemniakiem?"

                luszcz4 "TAK, jestem ziemniakiem z pola grzegrzóła"

                tanya "..."

                luszcz4 "No wiesz, tego grzegrzóła co przy jeziorze mieszka!"

                tanya "..."
                tanya "Nie wiem kim jest grzegrzół, ale wiedz, że ja na froncie to zjadałam ziemniaki!"

                hide tanya 
                luszcz4 "..."

                burmistrz "Ekheem, potrzebujesz tu czegoś... ziemniaku?"

                show luszcz ziemniak at center

                luszcz4 "Chciałem się zapisać na turniej!"

                burmistrz "Emmm, na turniej? Przecież jesteś ziemniakiem!"

                luszcz4 "Uważasz, że jak jest się ziemniakiem to nie można brac udziału w walkach!? Hmmmm?"

                burmistrz "Nie! nie o to mi cho..."

                luszcz4 "Jest pan risistą, który dyskryminuje ziemniaki Panie Burmistrzu!?"

                burmistrz "Nie! Nie! Już cię wpisuje szanowny Panie Ziemniaku"

                luszcz4 "No i tak powinno być!"

                burmistrz "Najmocniej Pana przepraszam, jeszcze raz..."

                luszcz4 "Skoro formalności załatwione to ja pana już zostawię."

                burmistrz "..."

            else:
                show luszcz maid at ukłon

                luszcz "Przepraszam najmocniej panienkę za moją obecność."
                luszcz3 "Nazywam się Kunegunda i jestem Pokojówką w rezydencji szanownego Pana Jeffreya Epsteina."
                luszcz3 "Czy mogę jakoś panience pomóc?"

                tanya "eee, yyy eee nie nic nie trzeba"
                tanya "Ja już chyba pójdę..."

                show luszcz maid at ukłon

                luszcz3 "W takim razie życzę panience udanej drogi."

                hide tanya 

                luszcz3 "..."

                luszcz "(Jestem zajebistą pokojówką!)"

                burmistrz "Ekheem, panno Kunegundo, co w takim razie sprawadza panią tutaj?"

                show luszcz maid at center

                luszcz3 "Mój mistrz poprosił mnię, abym w jego imieniu wzieła udział w turnieju, który ma sie tu odbyć."
                luszcz3 "Czy dobrze trafiłam, szanowny Panie Burmistrzu?"

                burmistrz "Oh, tak oczywiście, już panienkę zapisuję, panienko Kunegundo"

                luszcz3 "Dziekuję bardzo za tą przysługę, Panie Burmistrzu."

                burmistrz "Ależ to nie był żaden problem!"

                show luszcz maid at ukłon

                luszcz3 "W takim razie, ja Pana opuszczę i jeszcze raz dziękuje za wszystko."

                burmistrz "Powodzenia w turnieju!"
        
        $ renpy.music.set_volume(0.5, delay=0.3)
        scene bg bal12 with fade

        if przebranie == 1:
            show luszcz okabe at center
        else:
            if przebranie == 2:
                show luszcz ziemniak at center
            else:
                show luszcz maid at center
        
        luszcz "(Dobra, udało mi się zapisać)"
        luszcz "(Teraz tylko muszę poczekać na rozpoczęcie turnieju...)"

        rem "Siostrzyczko, siostrzyczko jaką masz strategie na turniej?"

        ram "Phyy, zamierzam skopać im wszystkim dupę moimi ślicznymi nóżkami"

        luszcz "(..?)"

        if przebranie == 1:
            show luszcz okabe at left
        else:
            if przebranie == 2:
                show luszcz ziemniak at left
            else:
                show luszcz maid at left

        show ram neutral:
            xalign 0.55
            yalign 1.0
        show rem neutral:
            xalign 0.95
            yalign 1.0

        rem "Siostrzyczko, siostrzyczko ty jesteś taka wspaniała!"
        rem "..."

        if przebranie == 1:
            rem "Kim pan jest?"

            if raem_wu == 1:
                luszcz "(O boże, tylko nie one)"

            luszcz1 "Jam jest Jaciem Czułsz, Szalony Naukowiec walczący z organiazacją!"
            luszcz1 "Mwuahahahaha!"

            rem "Siostrzyczko, siostrzyczko to chyba jakiś dziwak jest!"

            ram "Rem, Rem nie powinniśmy się zadawać z tego typu ludźmi"

            rem "Zgadzam się siostrzyczko, powinniśmy się stąd oddalić"

            hide rem 
            hide ram

            luszcz1 "..."
            luszcz1 "Nie jestem dziwakiem, jestem szalonym naukowcem..."

        else:
            if przebranie == 2:
                rem "Kim pan jest?"

                if raem_wu == 1:
                    luszcz "(O boże, tylko nie one)"

                luszcz4 "Ziemniak"

                rem "Ziemniak?"

                luszcz4 "Ziemniak!"

                rem "..."
                ram "Rem, Rem mam złe przeczucie, chodźmy już stąd"

                rem "Zgadzam się, chodźmy stąd"

                hide rem 
                hide ram

                luszcz4 "..."
                luszcz4 "Ziemniak..."

            else:
                rem "Hmmmm?"

                if raem_wu == 1:
                    luszcz "(O boże, tylko nie one)"
                
                luszcz3 "..?"

                rem "Ohhh, przepraszam nie wiedziałam, ze tu będzie jakaś pokojówka oprócz mnie i mojej wspaniałej siostrzyczki!"

                ram "Hmmm, doprawdy jestem wspaniała, lecz ja również nie spodziewałam się spotkać innej pokojówki"

                show luszcz maid at ukłon

                luszcz3 "Nazywam się Kunegunda i jestem Pokojówką w rezydencji szanownego Pana Jeffreya Epsteina."

                show rem neutral at ukłon

                rem "Ja nazywam się Rem, a moja siostrzyczka nazywa się Ram i obie służymy w rezydencji Roswaala"

                ram "Słyszałam dużo dobrego o panu Epsteinie od naszego mistrza, podobno potrafi sprawić, że nawet najbardziej wpływowi ludzie tracą swoje hamulce..."

                rem "Ram, nie powinnaś tak wypytywać o pracodawcę naszej nowej znajomej."

                ram "Doprawdy? A ja sądziłam, że rozmowa o pracodawcach to całkiem naturalny temat wśród pokojówek."

                luszcz3 "..."

                rem "Wybacz jej proszę. Moja siostrzyczka bywa czasem nieco zbyt bezpośrednia."

                luszcz3 "Ależ nic się nie stało, po prostu mój Pan niezbyt lubi się chwalić znajomościami, więc się zaskoczyłam, że tak się o nim mówi"

                ram "Och? A więc pan Epstein jest człowiekiem skromnym? Tego akurat nie spodziewałabym się po kimś o tak rozległych znajomościach"

                rem "Ram, naprawdę jesteś dziś wyjątkowo rozmowna"

                ram "Po prostu staram się podtrzymywać konwersację, Rem"

                luszcz3 "Mój pan ceni sobie dyskrecję. Uważa, że pewne sprawy powinny pozostawać za zamkniętymi drzwiami"

                rem "To bardzo rozsądne podejście. W końcu nie wszystko, co dzieje się w posiadłości, powinno być publiczne"

                ram "Doprawdy? W takim razie mam nadzieję, że dzisiejszy bal nie kryje zbyt wielu tajemnic"

                luszcz3 "Hehe... Oby, panno Ram."

        burmistrz "Uwaga, uwaga! Za chwile rozpoczynamy losowanie do grup! Proszę wszystkich uczestników turnieju o zebranie się!"

        if przebranie == 3:

            rem "Siostrzyczko, siostrzyczko musimy się pospieszyć na losowanie!"

            ram "Rem, Rem masz racje musimy już iść!"

            show rem at ukłon

            rem "Dziękujemy za tą przyjemną rozmowę panienko Kunegundo, lecz na nas już czas"

            hide rem
            hide ram

            luszcz3 "…"

            luszcz "(Ja chyba też powinienem się pospieszyć)"

        else:

            luszcz "(Chyba powinienem tam już pójść)"


        $ renpy.music.set_volume(1.0, delay=0.3)
        scene bg bal11 with fade

        if przebranie == 1:
            show luszcz okabe at left
        else:
            if przebranie == 2:
                show luszcz ziemniak at left
            else:
                show luszcz maid at left
        
        show burmistrz neutral at slightright

        burmistrz "Ekheem, a więc drodzy państwo…"
        burmistrz "Za chwilę rozpoczniemy turniej walk Clash Royale, lecz zanim to nastąpi, musimy dokonać oficjalnego przydziału uczestników do poszczególnych grup."
        burmistrz "Każdy z zawodników zostanie przypisany do jednej z grup, w której zmierzy się z pozostałymi uczestnikami."
        burmistrz "Przypominam, że awansuje do kolejnego etapu wyłącznie 1 i 2 miejsce w grupie!"
        burmistrz "A teraz, bez zbędnego przedłużania, przejdźmy do najważniejszej części czyli losowania!"

        if tanya_znana == 1:
            luszcz "(Oby tylko nie trafić na Hanibala...)"
        else:
            luszcz "(Oby tylko nie trafić na tą typiare co nie lubi konwencji genewskiej...)"

        burmistrz "A tylko jakby co ja już was wylosowałem więc tylko pokażę wam grupy"

        luszcz "(Aha, ale scam)"

        if przebranie == 1:
            show turniej11
        else:
            if przebranie == 2:
                show turniej12
            else:
                show turniej13

        burmistrz "Tadam!"

        luszcz "(Emmm po zobaczeniu mojej grupy myślałem, że ustawione, ale chyba jednak nie)"

        if przebranie == 1:
            hide turniej11
        else:
            if przebranie == 2:
                hide turniej12
            else:
                hide turniej13

        burmistrz "W takim razie skoro grupy już ustalone to zapraszam zawodników do ustawienia się w wyznaczonych miejscach do walki!"

        luszcz "(Na początku walczę z Ram...)"
        luszcz "(No cóż, lepiej udam się już na pole walki…)"

        scene bg bal13 with fade

        if przebranie == 1:
            show luszcz okabe at left
        else:
            if przebranie == 2:
                show luszcz ziemniak at left
            else:
                show luszcz maid at left

        luszcz "(To chyba tutaj)"

        show ram neutral right at right

        if przebranie == 1:
            ram "…"
            ram "Zabiję cię!"

            jump speedfight21

        else:
            if przebranie == 2:
                ram "…"

                luszcz4 "…"

                ram "…"

                jump speedfight21
            
            else:
                ram "Ohhh, panienka Kunegunda, nie spodziewałam się, że panienka też będzie walczyć"

                luszcz3 "Mój mistrz mnie o to poprosił, więc walczę."

                ram "Rozumiem, w takim razie życzę panience powodzenia i niech wygra najlepsza!"

                show luszcz maid at ukłon

                luszcz3 "Niech wygra najlepsza."

                jump speedfight21



        label wygranko_speedfight21:
            $ ram_sf = 1
            play music "audio/music/turniej.mp3"
            scene bg bal13 with fade
            if przebranie == 1:
                show luszcz okabe at left
            else:
                if przebranie == 2:
                    show luszcz ziemniak at left
                else:
                    show luszcz maid at left

            show ram neutral right at right

            if przebranie == 3:
                ram "Dziękuję za pojedynek panienko Kunegundo"
                ram "Dzięki tobie byłam wstanie zauważyć swoje własne słabości"
                ram "Możliwość zdobycia takiej lekcji pokory od panienki to wielki zaszczyt"

                luszcz3 "Również dziękuję za pojedynek, panienko Ram."
                luszcz3 "Do zobaczenia później."

                hide ram 

                luszcz3 "…"

            else:
                rem "Nie odzywaj się do mnie!"

                hide ram

                if przebranie == 1:
                    luszcz1 "…"
                else:
                    luszcz4 "…"


            luszcz "(EZZZZZZZZZZZZZZZZZZZZZ)"
            luszcz "(Dobrze zacząłem, teraz tylko utrzymać poziom!)"

            jump after_speedfight21


        label przegranko_speedfight21:
            play music "audio/music/turniej.mp3"
            scene bg bal13 with fade
            if przebranie == 1:
                show luszcz okabe at left
            else:
                if przebranie == 2:
                    show luszcz ziemniak at left
                else:
                    show luszcz maid at left

            show ram neutral right at right

            if przebranie == 3:
                ram "Dziękuję za pojedynek panienko Kunegundo"
                ram "Byłaś niezwykle tuff przeciwniczką"

                luszcz3 "I wzajemnie panienko Ram"

                hide ram 

                luszcz3 "…"

            else:
                ram "…"
                ram "żałosne"

                hide ram

                if przebranie == 1:
                    luszcz1 "…"
                else:
                    luszcz4 "…"

            luszcz "(Kurwa przegrałem…)"
            luszcz "(Trudno, jeśli wygram kolejne 2 walki to mam jeszcze szanse dostać się do kolejnej rundy, więc muszę się postarać!)"

            jump after_speedfight21


        label after_speedfight21:
            if ram_sf == 1:
                if przebranie == 1:
                    show turniej21
                else:
                    if przebranie == 2:
                        show turniej22
                    
                    else:
                        show turniej23

            else:
                if przebranie == 1:
                    show turniej31
                
                else:
                    if przebranie == 2:
                        show turniej32
                    
                    else:
                        show turniej33

            luszcz "(Następną walke mam z Rem...)"
            luszcz "(Powinienem udać się na odpowiednią arenę)"

            if ram_sf == 1:
                if przebranie == 1:
                    hide turniej21
                else:
                    if przebranie == 2:
                        hide turniej22
                    
                    else:
                        hide turniej23

            else:
                if przebranie == 1:
                    hide turniej31
                
                else:
                    if przebranie == 2:
                        hide turniej32
                    
                    else:
                        hide turniej33

            scene bg bal14 with fade
            if przebranie == 1:
                show luszcz okabe at left
            else:
                if przebranie == 2:
                    show luszcz ziemniak at left
                else:
                    show luszcz maid at left

            show rem neutral at right

            ""

            if przebranie == 3:
                luszcz3 "Witaj panienko Rem, mam nadzieję, że nasz pojedynek będzie również wspaniały jak ten, który stoczyłam z Pani siostrą!"

                rem "Bardzo się zaskoczyłam kiedy dowiedziałam się, ze panienka bierze udział w turnieju."
                rem "Mam nadzieję, że stoczymy wyrównany pojedynek!"
            
            else:
                if przebranie == 1:
                    luszcz1 "Mwuaahhha, a więc to Ciebie organizacja wystawiła do walki ze mną!"
                    luszcz1 "Spodziewałem się kogoś bardziej muskularnego!"

                    if ram_sf == 1:
                        rem "Pomszczę porażkę mojej siostrzyczki! Nie zamierzam pozwolić, byś potraktował tę walkę równie lekko!"
                    else:
                        rem "Przegrałeś z moją wspaniałą siostrzyczką, więc przestań się wygłupiać, a zacznij szykować się na porażkę!"

                
                else:
                    luszcz4 "Wygląda na to, że jesteś moją kolejną przeciwniczką"

                    if ram_sf == 1:
                        rem "Pomszczę porażkę mojej siostrzyczki! Nie zamierzam pozwolić, byś potraktował tę walkę równie lekko!"

                    else:
                        rem "Słyszałam od siostrzyczki, że wcale nie jesteś wyjatkowy, więc szykuj się na porażkę!"
            
            jump speedfight31
        
        label wygranko_speedfight31:
            $ rem_sf = 1
            play music "audio/music/turniej.mp3"
            scene bg bal14 with fade
            if przebranie == 1:
                show luszcz okabe at left
            else:
                if przebranie == 2:
                    show luszcz ziemniak at left
                else:
                    show luszcz maid at left

            show rem neutral at right

            if przebranie == 3:
                rem "Dziękuję za pojedynek panienko Kunegundo"
                rem "Nastepnym razem postaram się jeszcze bardziej, aby sprostać panienki oczekiwanią!"

                luszcz3 "Ja również dziękuję za pojedynek, panienko Ram."
                luszcz3 "Do zobaczenia później."

                hide rem 

                luszcz3 "…"

            else:
                rem "Zabiję cię kiedyś!"

                hide rem

                if przebranie == 1:
                    luszcz1 "…"
                else:
                    luszcz4 "…"


            luszcz "(EZZZZZZZZZZZZZZZZZZZZZ)"
            luszcz "(Dobrze poszło, teraz tylko utrzymać poziom!)"

            jump after_speedfight31


        label przegranko_speedfight31:
            play music "audio/music/turniej.mp3"
            scene bg bal14 with fade
            if przebranie == 1:
                show luszcz okabe at left
            else:
                if przebranie == 2:
                    show luszcz ziemniak at left
                else:
                    show luszcz maid at left

            show rem neutral at right

            if przebranie == 3:
                rem "Dziękuję za pojedynek panienko Kunegundo"
                rem "Byłaś wspaniałą przeciwniczką!"
                rem "Mam nazieję, że kiedyś jeszcze powtórzymy nasz pojedynek!"

                luszcz3 "I wzajemnie panienko Ram, wzajemnie..."

                hide rem 

                luszcz3 "…"

            else:
                rem "…"
                rem "żałosne"

                hide rem

                if przebranie == 1:
                    luszcz1 "…"
                else:
                    luszcz4 "…"

            luszcz "(Kurwa przegrałem…)"

            if ram_sf == 0:
                luszcz "(Ehhh, chyba już po ptakach, ale i tak nie powinnienem się poddawać!)"
            else:
                luszcz "(Trudno, jeśli wygram kolejne następną walkę to mam chyba jeszcze szanse dostać się do kolejnej rundy, więc muszę się postarać!)"

            jump after_speedfight31

        label after_speedfight31:
            if ram_sf == 1:
                if rem_sf == 1:
                    if przebranie == 1:
                        show turniej41
                    else:
                        if przebranie == 2:
                            show turniej42
                        
                        else:
                            show turniej43
                else:
                    if przebranie == 1:
                        show turniej51
                    else:
                        if przebranie == 2:
                            show turniej52
                        
                        else:
                            show turniej53

            else:
                if rem_sf == 1:
                    if przebranie == 1:
                        show turniej61
                    else:
                        if przebranie == 2:
                            show turniej62
                        
                        else:
                            show turniej63
                else:
                    if przebranie == 1:
                        show turniej71
                    else:
                        if przebranie == 2:
                            show turniej72
                        
                        else:
                            show turniej73

            luszcz "(Następną walke mam z niejaką Faris NyanNyan...)"
            luszcz "(Powinienem udać się na odpowiednią arenę)"

            if ram_sf == 1:
                if rem_sf == 1:
                    if przebranie == 1:
                        hide turniej41
                    else:
                        if przebranie == 2:
                            hide turniej42
                        
                        else:
                            hide turniej43
                else:
                    if przebranie == 1:
                        hide turniej51
                    else:
                        if przebranie == 2:
                            hide turniej52
                        
                        else:
                            hide turniej53

            else:
                if rem_sf == 1:
                    if przebranie == 1:
                        hide turniej61
                    else:
                        if przebranie == 2:
                            hide turniej62
                        
                        else:
                            hide turniej63
                else:
                    if przebranie == 1:
                        hide turniej71
                    else:
                        if przebranie == 2:
                            hide turniej72
                        
                        else:
                            hide turniej73

            scene bg bal15 with fade
            if przebranie == 1:
                show luszcz okabe at left
            else:
                if przebranie == 2:
                    show luszcz ziemniak at left
                else:
                    show luszcz maid at left

            show faris neutral at right

            ""

            if przebranie == 1:
                luszcz1 "A więc to ty jesteś kolejną wysłanniczką organizacji, z którą przyjdzie mi się mierzyć!"

                faris "Fufu~! Jakże pochopne oskarżenia! Czyżbyś również padł ofiarą knowań tych przeklętych szczurów?"

                luszcz1 "Hmph... Zbyt wiele razy krzyżowali moje plany, bym mógł komukolwiek zaufać."

                faris "Ach, doskonale rozumiem! Faris od dawna toczy z nimi wojnę w cieniu! Ich mroczne intrygi sięgają nawet najgłębszych zakamarków Akihabary!"

                luszcz1 "Zatem oboje jesteśmy pionkami w ich chorej grze... Cóż za parszywy obrót wydarzeń."

                faris "Nyan~! Lecz niech cię to nie zwiedzie, tajemniczy wojowniku! Kocia księżniczka nigdy nie ugina karku przed Organizacją!"

                luszcz1 "Być może... Lecz zanim poznam prawdę o twoich zamiarach, muszę przekonać się, ile warte są twoje umiejętności."

                faris "Ohohoho~! Czyżbyś rzucał wyzwanie Faris NyanNyan?! Niechaj więc przemówią nasze ostrza!"

                luszcz1 "Przygotuj się. Nie zamierzam okazać ci litości."

                faris "Fufu~! Niechaj pradawne moce kociej galaktyki rozświetlą tę arenę! Nyan!"

            else:
                if przebranie == 2:
                    luszcz4 "Kolejna pokojówka!? Czuję się jak pyra w stoku pokojówek!"

                    faris "NANI?! Czyżbyś był... pradawnym ziemniaczkiem?!"
                    faris "Ach, teraz rozumiem! To musi być jedna z tajnych technik Organizacji! Ziemniaczana infiltracja!"

                    luszcz4 "..."
                    
                    faris "Fufu~! Nie musisz nic mówić! Faris zna twoją tajemnicę! Skrywasz się pod postacią niewinnej bulwy, by siać chaos wśród ludzi!"
                    faris "Lecz nie oszukasz kociej księżniczki! Twoje ziemniaczane imperium kończy się tutaj! NYAN~!"

                else:
                    show luszcz maid at ukłon

                    luszcz3 "Ohhh, witam kolejną szanowną pokojówkę. Mam nadzieję, że dzięki temu pojedynkowi będziemy obie wstanie wiele się nauczyć!"

                    faris "Oho? Kolejna pokojówka? I to jaka profesjonalna! Nawet ukłon masz opanowany do perfekcji, nyan..."
                    faris "Faris zaczynają już denerwować wasze nienagane miauniery!"
                    faris "Zobaczmy ile zostanie z tej fasady jak już cię pokonam! Nyan!"
            
            jump speedfight41

        label wygranko_speedfight41:
            $ timer += 15
            $ faris_sf = 1
            play music "audio/music/turniej.mp3"
            scene bg bal15 with fade
            if przebranie == 1:
                show luszcz okabe at left
            else:
                if przebranie == 2:
                    show luszcz ziemniak at left
                else:
                    show luszcz maid at left

            show faris neutral at right

            if przebranie == 1:
                luszcz1 "Fuhahahaha! Wygląda na to, że tym razem zwycięstwo należy do mnie! Czyżbyś nie doceniła potęgi szalonego naukowca?!"

                faris "N-NANI?! Niemożliwe! Jakim cudem moje kocie moce okazały się niewystarczające?!"

                luszcz1 "To oczywiste! Wszystko było częścią mojego genialnego planu! Przewidziałem każdy twój ruch!"

                faris "Tch... A więc tak wygląda prawdziwa moc szalonego naukowca... Faris będzie musiała zrewidować swoje dotychczasowe teorie!"

                luszcz1 "Fuhahaha! Zapamiętaj tę porażkę! To dopiero początek moich eksperymentów!"

                faris "Nie ciesz się przedwcześnie, Jaciemiu Czułszu! Kocia księżniczka jeszcze powróci! Nyan!"

                faris "Jednakże... muszę przyznać, że twoje zdolności zasługują na pewne uznanie!"

                luszcz1 "Oho? Czyżby dumna kocia księżniczka właśnie oddała mi hołd?"

                faris "Nie wyciągaj pochopnych wniosków! Faris ma dla ciebie specjalną nagrodę za ten niezwykły pojedynek!"
                faris "Oto zgrzewka legendarnego Dr Peppera! Nektar geniuszy i boski napój dla prawdziwych naukowców! Nyan~!"

                luszcz1 "Fuhahaha! Doskonały wybór! Najwyraźniej posiadasz nie tylko kocią magię, ale i wybitny gust!"

                faris "Fufu~! Niechaj ten napój przypomina ci o naszej rywalizacji! Jeszcze się spotkamy, szalony naukowcze!"

                hide faris

                if drpepper == 0:
                    $ ile_item += 1
                $ drpepper += 6
                "{i}*DrPepper x 6 został dodany do ekwipunku*{/i}"
            
            else:
                if przebranie == 2:
                    faris "N-NANI?! Faris naprawdę przegrała z... ziemniaczkiem?!"
                    faris "Niepojęte! A więc pradawna ziemniaczana moc była znacznie potężniejsza, niż przypuszczałam!"

                    luszcz4 "Hehehe..."

                    faris "Fufu~! Muszę przyznać, że jesteś naprawdę niezwykłym przeciwnikiem! Faris jeszcze nigdy nie spotkała kogoś takiego jak ty!"
                    faris "Ale to jeszcze nie koniec! Kocia księżniczka nie zapomina o swoich porażkach! Jeszcze się spotkamy, nyan!"

                    hide faris

                    luszcz4 "..."

                else:
                    luszcz3 "Och, cóż za pojedynek! Dziękuję ci za ten niezwykły pojedynek i mam nadzieję, że nie uraziłam cię swoją skromną osobą."

                    faris "N-NANI?! Jak to możliwe?! Faris NyanNyan... pokonana przez pokojówkę?!"

                    luszcz3 "Hehe~! Wygląda na to, że moje pokojówkowe szkolenie nie poszło na marne."

                    faris "Tch... Nie ciesz się tak! To z pewnością podstęp Organizacji! Ich wpływy sięgają nawet wyników turnieju!"
                    faris "Nyan... Jeszcze się spotkamy, pokojówko! Faris nie zapomni tej porażki!"

                    luszcz3 "Będę z niecierpliwością wyczekiwać naszego kolejnego spotkania. Dziękuję za pojedynek!"

                    hide faris

                    luszcz3 "…"

            jump after_speedfight41

        label przegranko_speedfight41:
            $ timer += 15
            play music "audio/music/turniej.mp3"
            scene bg bal15 with fade
            if przebranie == 1:
                show luszcz okabe at left
            else:
                if przebranie == 2:
                    show luszcz ziemniak at left
                else:
                    show luszcz maid at left

            show faris neutral at right

            if przebranie == 1:
                faris "Fufu~! Wygląda na to, że tym razem kocia księżniczka okazała się górą! Nyan~!"

                luszcz1 "N-NANI?! Niemożliwe! Jakim cudem mój genialny plan zakończył się porażką?!"

                faris "Ehehe~! Nawet szalony naukowiec nie jest w stanie przewidzieć wszystkich ruchów Faris!"

                luszcz1 "Tch... A więc Organizacja posunęła się dalej, niż przypuszczałem... Czyżbyś była ich tajną bronią?!"

                faris "Fufu~! Faris nie ma nic wspólnego z żadną Organizacją! Ale muszę przyznać, że jesteś naprawdę interesującym przeciwnikiem!"

                luszcz1 "Heh... Nie myśl, że to koniec! Następnym razem to ja zwyciężę!"

                faris "Faris będzie czekać! A na pocieszenie... może zgrzewka Dr Peppera? Nyan~!"

                luszcz1 "Dr Pepper?! Hmph... Wygląda na to, że jednak posiadasz odrobinę naukowego gustu..."

                if drpepper == 0:
                    $ ile_item += 1
                $ drpepper += 6
                "{i}*DrPepper x 6 został dodany do ekwipunku*{/i}"

                faris "Do zomiauczenia, szalony naukowcze! Nyan~!"

                hide faris 

                luszcz1 "..."
            
            else:
                if przebranie == 2:
                    faris "Fufu~! Wygląda na to, że Faris jednak miała rację! Nawet pradawny ziemniaczek nie jest w stanie pokonać kociej księżniczki!"

                    luszcz4 "..."

                    faris "N-NANI?! Czyżbyś nie zamierzał nawet skomentować swojej porażki?!"

                    luszcz4 "..."

                    faris "Ach, rozumiem! Godność pradawnej bulwy nie pozwala ci przyznać się do porażki! Fufu~!"

                    luszcz4 "..."

                    faris "To był naprawdę niezwykły pojedynek! Faris z pewnością jeszcze długo będzie wspominać spotkanie z tak tajemniczym przeciwnikiem!"

                    faris "Do zomiauczenia! Nyan~!"

                    hide faris 

                    luszcz4 "..."
                
                else:
                    faris "Fufu~! I to się nazywa zwycięstwo! Mam nadzieję, że teraz już rozumiesz, że z Faris nie ma żartów! Nyan~!"

                    luszcz3 "Och, muszę przyznać, że nie doceniłam twoich umiejętności. Dziękuję za ten wspaniały pokaz, który tu urządziłaś!"

                    faris "Heh! Przynajmniej potrafisz pogodzić się z porażką. Chociaż te twoje przesadnie uprzejme teksty nadal mnie irytują!"

                    luszcz3 "Ara ara~! Czyżby moja uprzejmość była aż tak nieznośna?"

                    faris "Nie próbuj mnie teraz prowokować! Tch... Następnym razem też cię pokonam! Nyan!"

                    luszcz3 "W takim razie będę musiała lepiej przygotować się na nasze kolejne spotkanie. Do zobaczenia panienko Faris NyanNyan!"

                    hide faris 

                    luszcz3 "..."

            jump after_speedfight41

        label after_speedfight41:
            luszcz "(Sprawdźmy jak wygląda tabela turniejowa...)"

            if ram_sf == 1:
                if rem_sf == 1:
                    if faris_sf == 1:
                        # Luszcz1, Faris2
                        if przebranie == 1:
                            show turniej81
                        else:
                            if przebranie == 2:
                                show turniej82
                            
                            else:
                                show turniej83
                    else:
                        # Faris1, Luszcz2
                        if przebranie == 1:
                            show turniej91
                        else:
                            if przebranie == 2:
                                show turniej92
                            
                            else:
                                show turniej93

                else:
                    if faris_sf == 1:
                        # Luszcz1, Faris2
                        if przebranie == 1:
                            show turniej101
                        else:
                            if przebranie == 2:
                                show turniej102
                            
                            else:
                                show turniej103
                    else:
                        # Faris1, luszcz-ram-rem
                        if przebranie == 1:
                            show turniej111
                        else:
                            if przebranie == 2:
                                show turniej112
                            
                            else:
                                show turniej113
                    

            else:
                if rem_sf == 1:
                    if faris_sf == 1:
                        # Luszcz-faris-ram
                        if przebranie == 1:
                            show turniej121
                        else:
                            if przebranie == 2:
                                show turniej122
                            
                            else:
                                show turniej123
                    else:
                        # Faris1, Ram2
                        if przebranie == 1:
                            show turniej131
                        else:
                            if przebranie == 2:
                                show turniej132
                            
                            else:
                                show turniej133

                else:
                    if faris_sf == 1:
                        # Faris1, Ram2
                        if przebranie == 1:
                            show turniej141
                        else:
                            if przebranie == 2:
                                show turniej142
                            
                            else:
                                show turniej143
                    else:
                        # Faris1, Ram2
                        if przebranie == 1:
                            show turniej151
                        else:
                            if przebranie == 2:
                                show turniej152
                            
                            else:
                                show turniej153
            
            if ram_sf == 1 and rem_sf == 1 and faris_sf == 1 or ram_sf == 1 and rem_sf == 1 and faris_sf == 0 or ram_sf == 1 and rem_sf == 0 and faris_sf == 1:
                luszcz "(No i sigma, dostałem sie do półfinału!)"
                luszcz "(Pójdę już na arenę gdzie będę walczył)"
                

                if ram_sf == 1:
                    if rem_sf == 1:
                        if faris_sf == 1:
                            # Luszcz1, Faris2
                            if przebranie == 1:
                                hide turniej81
                            else:
                                if przebranie == 2:
                                    hide turniej82
                                
                                else:
                                    hide turniej83
                        else:
                            # Faris1, Luszcz2
                            if przebranie == 1:
                                hide turniej91
                            else:
                                if przebranie == 2:
                                    hide turniej92
                                
                                else:
                                    hide turniej93

                    else:
                        if faris_sf == 1:
                            # Luszcz1, Faris2
                            if przebranie == 1:
                                hide turniej101
                            else:
                                if przebranie == 2:
                                    hide turniej102
                                
                                else:
                                    hide turniej103
                        else:
                            # Faris1, luszcz-ram-rem
                            if przebranie == 1:
                                hide turniej111
                            else:
                                if przebranie == 2:
                                    hide turniej112
                                
                                else:
                                    hide turniej113
                        

                else:
                    if rem_sf == 1:
                        if faris_sf == 1:
                            # Luszcz-faris-ram
                            if przebranie == 1:
                                hide turniej121
                            else:
                                if przebranie == 2:
                                    hide turniej122
                                
                                else:
                                    hide turniej123
                        else:
                            # Faris1, Ram2
                            if przebranie == 1:
                                hide turniej131
                            else:
                                if przebranie == 2:
                                    hide turniej132
                                
                                else:
                                    hide turniej133

                    else:
                        if faris_sf == 1:
                            # Faris1, Ram2
                            if przebranie == 1:
                                hide turniej141
                            else:
                                if przebranie == 2:
                                    hide turniej142
                                
                                else:
                                    hide turniej143
                        else:
                            # Faris1, Ram2
                            if przebranie == 1:
                                hide turniej151
                            else:
                                if przebranie == 2:
                                    hide turniej152
                                
                                else:
                                    hide turniej153

                jump tanya_sfight

            if ram_sf == 0 and rem_sf == 1 and faris_sf == 0 or ram_sf == 0 and rem_sf == 0 and faris_sf == 1 or ram_sf == 0 and rem_sf == 0 and faris_sf == 0:
                luszcz "(…)"
                luszcz "(Siara i chipsy)"
                luszcz "(Cid mnie chyba za to zabije)"

                if ram_sf == 1:
                    if rem_sf == 1:
                        if faris_sf == 1:
                            # Luszcz1, Faris2
                            if przebranie == 1:
                                hide turniej81
                            else:
                                if przebranie == 2:
                                    hide turniej82
                                
                                else:
                                    hide turniej83
                        else:
                            # Faris1, Luszcz2
                            if przebranie == 1:
                                hide turniej91
                            else:
                                if przebranie == 2:
                                    hide turniej92
                                
                                else:
                                    hide turniej93

                    else:
                        if faris_sf == 1:
                            # Luszcz1, Faris2
                            if przebranie == 1:
                                hide turniej101
                            else:
                                if przebranie == 2:
                                    hide turniej102
                                
                                else:
                                    hide turniej103
                        else:
                            # Faris1, luszcz-ram-rem
                            if przebranie == 1:
                                hide turniej111
                            else:
                                if przebranie == 2:
                                    hide turniej112
                                
                                else:
                                    hide turniej113
                        

                else:
                    if rem_sf == 1:
                        if faris_sf == 1:
                            # Luszcz-faris-ram
                            if przebranie == 1:
                                hide turniej121
                            else:
                                if przebranie == 2:
                                    hide turniej122
                                
                                else:
                                    hide turniej123
                        else:
                            # Faris1, Ram2
                            if przebranie == 1:
                                hide turniej131
                            else:
                                if przebranie == 2:
                                    hide turniej132
                                
                                else:
                                    hide turniej133

                    else:
                        if faris_sf == 1:
                            # Faris1, Ram2
                            if przebranie == 1:
                                hide turniej141
                            else:
                                if przebranie == 2:
                                    hide turniej142
                                
                                else:
                                    hide turniej143
                        else:
                            # Faris1, Ram2
                            if przebranie == 1:
                                hide turniej151
                            else:
                                if przebranie == 2:
                                    hide turniej152
                                
                                else:
                                    hide turniej153

                show eminem neutral at right

                cid "Coś ty odjebał!?"
                cid "Miałeś ukrywać swoją siłę, ale nie aż tak!"

                if przebranie == 1:
                    luszcz1 "Eeee, eee wszystko to było zgodnie z planem!"

                    cid "Gówno, a nie planem!"
                    cid "Mam cię dość łuszczu!"
                    cid "Zdejmuj ten kostium w tej chwili!"

                    luszcz1 "Eee y eee…"

                if przebranie == 2:
                    luszcz4 "eee Ziemniak!"

                    cid "Ja ci kurcze dam ziemniak!"
                    cid "Zdejmuj ten kostium w tej chwili!"

                    luszcz4 "Eee y eee…"

                if przebranie == 3:
                    luszcz3 "Panienka Kunegunda starała się z całych sił, lecz niestety to nie wystarczyło."

                    cid "Kobiety głosu nie mają!"
                    cid "Zdejmuj ten kostium w tej chwili!"

                    luszcz4 "Eee y eee…"

                cid "Teraz!"

                scene bg black with fade
                $ ekin = 1
                scene bg bal15 with fade

                show luszcz bal at left
                show eminem neutral at right

                cid "Zawiodłem się na tobie!"

                hide eminem
                
                luszcz "…"
                luszcz "pójdę lepiej już stąd…"

                jump jeden_odpadasz

            if ram_sf == 0 and rem_sf == 1 and faris_sf == 1 or ram_sf == 1 and rem_sf == 0 and faris_sf == 0:
                luszcz "(Eeeeee i co teraz?)"
                luszcz "(…)"
                luszcz "(Pójdę chyba spytać burmistrza co teraz)"

                if ram_sf == 1:
                    if rem_sf == 1:
                        if faris_sf == 1:
                            # Luszcz1, Faris2
                            if przebranie == 1:
                                hide turniej81
                            else:
                                if przebranie == 2:
                                    hide turniej82
                                
                                else:
                                    hide turniej83
                        else:
                            # Faris1, Luszcz2
                            if przebranie == 1:
                                hide turniej91
                            else:
                                if przebranie == 2:
                                    hide turniej92
                                
                                else:
                                    hide turniej93

                    else:
                        if faris_sf == 1:
                            # Luszcz1, Faris2
                            if przebranie == 1:
                                hide turniej101
                            else:
                                if przebranie == 2:
                                    hide turniej102
                                
                                else:
                                    hide turniej103
                        else:
                            # Faris1, luszcz-ram-rem
                            if przebranie == 1:
                                hide turniej111
                            else:
                                if przebranie == 2:
                                    hide turniej112
                                
                                else:
                                    hide turniej113
                        

                else:
                    if rem_sf == 1:
                        if faris_sf == 1:
                            # Luszcz-faris-ram
                            if przebranie == 1:
                                hide turniej121
                            else:
                                if przebranie == 2:
                                    hide turniej122
                                
                                else:
                                    hide turniej123
                        else:
                            # Faris1, Ram2
                            if przebranie == 1:
                                hide turniej131
                            else:
                                if przebranie == 2:
                                    hide turniej132
                                
                                else:
                                    hide turniej133

                    else:
                        if faris_sf == 1:
                            # Faris1, Ram2
                            if przebranie == 1:
                                hide turniej141
                            else:
                                if przebranie == 2:
                                    hide turniej142
                                
                                else:
                                    hide turniej143
                        else:
                            # Faris1, Ram2
                            if przebranie == 1:
                                hide turniej151
                            else:
                                if przebranie == 2:
                                    hide turniej152
                                
                                else:
                                    hide turniej153

                $ renpy.music.set_volume(1.0, delay=0.3)
                scene bg bal11 with fade
                if przebranie == 1:
                    show luszcz okabe at left
                else:
                    if przebranie == 2:
                        show luszcz ziemniak at left       
                    else:
                        show luszcz maid at left

                show burmistrz neutral at right

                if ram_sf == 0 and rem_sf == 1 and faris_sf == 1:
                    show faris neutral right at slightright
                    show ram neutral at center
                    
                    faris "I co teraz, burmistrzu?! Chyba nie zamierzasz zostawić nas z takim wynikiem?!"

                    ram "To twój turniej, więc chyba powinieneś wiedzieć, jak rozwiązuje się takie sytuacje!"

                    burmistrz "Eeee..."

                    faris "No powiedz, że coś! Nyan!"

                    ram "Naprawdę nie przygotowałeś żadnego regulaminu na wypadek remisu?!"

                    burmistrz "Eeeee, już wiem!"
                    burmistrz "Rzućcie kością o to kto przechodzi!"

                    faris "Hmph! Niech będzie! Faris pokaże wam, jak wygląda prawdziwe szczęście! Nyan!"

                    ram "Zobaczymy. Nie zamierzam oddać awansu bez walki."

                    burmistrz "Wspaniale! W takim razie proszę całą trójkę o podejście. Zaraz przygotujemy kości!"

                    luszcz "(Ech... zawsze te głupie kosći...)"

                    burmistrz "Trzymajcie kości i niech każdy rzuci na trzy!"

                    "{i}*Burmistrz wręczył kości całej trójce*{b}"

                    burmistrz "RAZ... DWA... TRZY, CZTERY!"

                    play sound "audio/sfx/dice.mp3"
                    $ renpy.pause(1.8)

                    label loskosc1:
                        $ koscik1 = renpy.random.randint(1, 6)
                        if koscik1 > 2:
                            label loskosc2:
                                $ koscik2 = renpy.random.randint(1, 5)
                                if 1 < koscik2 < koscik1:
                                    label loskosc3:
                                        $ koscik3 = renpy.random.randint(1, 4)

                                        if koscik3 < koscik2:
                                            jump after_loskosc1
                                        else:
                                            jump loskosc3
                                else:
                                    jump loskosc2
                        else:
                            jump loskosc1
                    
                    label after_loskosc1:
                        ram "Mnie wypadła [koscik3]..."

                        faris "Faris wyrzuciła [koscik2]! Nyan!"

                        if przebranie == 1:
                            luszcz1 "Mwuahaha, a mi wypadła [koscik1]!"

                            burmistrz "A więc mamy wyniki! Najmniej oczek wyrzuciła Ram, następnie Faris, a najwyższy wynik uzyskał Jaciem Czułsz!"

                            ram "Co?! To jakiś żart?!"

                            faris "N-NANI?! Faris przegrywa z Jaciemiem Czułszem?!"

                            show faris neutral

                            faris "Jednak twoja potęga jest naprawdę przeogromna! Nyan!"

                            luszcz1 "Mwuahahaha, wszystko tak jak zaplanowałem!"

                            show faris neutral right

                            burmistrz "W takim razie Ram odpada z turnieju, natomiast Faris i Jaciem Czułsz przechodzą do następnego etapu!"

                            ram "Tch... Niech wam będzie. Jeszcze nie powiedziałam ostatniego słowa!"

                            hide ram
                            show faris neutral right at center

                            show turniej161

                            burmistrz "Jaciem Czułsz zawalczy teraz z Tanyą na arenię 2, a Faris NyanNyan stoczy pojedynek z Prawą ręką NPPB na arenie 1!"

                            hide turniej161
                            show faris neutral

                            faris "Fufu~! W takim razie Faris będzie na ciebie czekać w wielkim finale! Nyan~!"

                            hide faris 

                            luszcz1 "..."

                        else:
                            if przebranie == 2:
                                luszcz4 "[koscik1]..."

                                burmistrz "A więc mamy wyniki! Najmniej oczek wyrzuciła Ram, następnie Faris, a najwyższy wynik uzyskał Ziemniak!"

                                ram "Co?! To jakiś żart?!"

                                faris "N-NANI?! Faris przegrywa z pyrką?!"

                                show faris neutral

                                faris "N-NANI?! Czyżby ziemniaczana moc była aż tak potężna?! Faris nie może tego lekceważyć! Nyan!"

                                luszcz4 "..."

                                show faris neutral right

                                burmistrz "W takim razie Ram odpada z turnieju, natomiast Faris i Ziemniak przechodzą do następnego etapu!"

                                ram "Tch... Niech wam będzie. Jeszcze nie powiedziałam ostatniego słowa!"

                                hide ram
                                show faris neutral right at center

                                show turniej162

                                burmistrz "Ziemniak zawalczy teraz z Tanyą na arenię 2, a Faris NyanNyan stoczy pojedynek z Prawą ręką NPPB na arenie 1!"

                                hide turniej162
                                show faris neutral

                                faris "Fufu~! W takim razie Faris będzie na ciebie czekać w wielkim finale! Nyan~!"

                                hide faris 

                                luszcz4 "..."

                            else:
                                luszcz3 "Na mojej kostce znajduje się liczba [koscik1]."

                                burmistrz "A więc mamy wyniki! Najmniej oczek wyrzuciła Ram, następnie Faris, a najwyższy wynik uzyskał panienka Kunegunda!"

                                ram "Co?! To jakiś żart?!"

                                faris "N-NANI?! Faris przegrywa z tą sztywną pokojówką?!"

                                luszcz3 "Przepraszam jeśli panienkę uraziłam, lecz nie miałam bezpośredniego wpływu na to co wypadnie na kostce."

                                burmistrz "W takim razie Ram odpada z turnieju, natomiast Faris i panienka Kunegunda przechodzą do następnego etapu!"

                                ram "Tch... Niech wam będzie. Jeszcze nie powiedziałam ostatniego słowa!"

                                hide ram
                                show faris neutral right at center
                                show turniej163

                                burmistrz "Panienka Kunegunda zawalczy teraz z Tanyą na arenię 2, a Faris NyanNyan stoczy pojedynek z Prawą ręką NPPB na arenie 1!"

                                hide turniej163
                                show faris neutral

                                faris "Gghhhh! W takim razie Faris będzie na ciebie czekać w wielkim finale! Nyan~!"

                                hide faris 

                                luszcz3 "..."
                        
                        luszcz "(Ja również powinienem udać się na arenę...)"
                        jump tanya_sfight

                if ram_sf == 1 and rem_sf == 0 and faris_sf == 0:
                    show rem neutral right at slightright
                    show ram neutral at center

                    rem "I co teraz, burmistrzu?! Chyba nie zamierzasz zostawić nas z takim wynikiem?!"

                    ram "To twój turniej, więc chyba powinieneś wiedzieć, jak rozwiązuje się takie sytuacje!"

                    burmistrz "Eeee..."

                    rem "No proszę, niech pan coś powie!"

                    ram "Naprawdę nie przygotowałeś żadnego regulaminu na wypadek remisu?!"

                    burmistrz "Eeeee, już wiem!"
                    burmistrz "Rzućcie kością o to, kto zajmie drugie miejsce!"

                    rem "Siostrzyczko, siostrzyczko dasz radę! Wierzę w Ciebie!"

                    ram "Hmmmm. To jasne, że dam radę!"

                    burmistrz "Wspaniale! W takim razie proszę całą trójkę o podejście. Zaraz przygotujemy kości!"

                    luszcz "(Ech... zawsze te głupie kości...)"

                    burmistrz "Trzymajcie kości i niech każdy rzuci na trzy!"

                    "{i}*Burmistrz wręczył kości całej trójce*{/i}"

                    burmistrz "RAZ... DWA... TRZY, CZTERY!"

                    play sound "audio/sfx/dice.mp3"
                    $ renpy.pause(1.8)

                    label loskosc4:
                        $ koscik1 = renpy.random.randint(1, 6)
                        if koscik1 > 2:
                            label loskosc5:
                                $ koscik2 = renpy.random.randint(1, 5)
                                if 1 < koscik2 < koscik1:
                                    label loskosc6:
                                        $ koscik3 = renpy.random.randint(1, 4)

                                        if koscik3 < koscik2:
                                            jump after_loskosc4
                                        else:
                                            jump loskosc6
                                else:
                                    jump loskosc5
                        else:
                            jump loskosc4
                    
                    label after_loskosc4:
                        $ kostka = renpy.random.randint(1, 3)
                        if kostka == 1:
                            ram "Mnie wypadła [koscik1]."

                            rem "Rem wyrzuciła [koscik2]!"

                            if przebranie == 1:
                                luszcz1 "Mwuahaha, a mi wypadła [koscik3]..."

                                burmistrz "A więc mamy wyniki! Najmniej oczek wyrzucił Jaciem Czułsz, następnie Rem, a najwyższy wynik uzyskała Ram!"
                            else:
                                if przebranie == 2:
                                    luszcz4 "[koscik3]..."

                                    burmistrz "A więc mamy wyniki! Najmniej oczek wyrzucił Ziemniak, następnie Rem, a najwyższy wynik uzyskała Ram!"
                                else:
                                    luszcz3 "Na mojej kostce znajduje się liczba [koscik3]."

                                    burmistrz "A więc mamy wyniki! Najmniej oczek wyrzuciła panienka Kunegunda, następnie Rem, a najwyższy wynik uzyskała Ram!"
                            
                            rem "Brawo siostrzyczko! Zwyciężyłaś!"

                            ram "Hee, mówiłam, że wygram"

                            luszcz "(Kurde przegrałem...)"
                            luszcz "(Ehhh lepiej już stąd pójdę zanim ktoś mnie rozpozna...)"

                            stop music
                            scene bg bal10 with fade
                            play music "audio/music/bal.mp3"
                            $ renpy.music.set_volume(0.25, delay=0.3)

                            if przebranie == 1:
                                show luszcz okabe at slightleft
                            else:
                                if przebranie == 2:
                                    show luszcz ziemniak at slightleft
                                else:
                                    show luszcz maid at slightleft

                            luszcz "(Cid mnie chyba za to zabije)"

                            show eminem neutral at slightright

                            cid "Coś ty odjebał!?"
                            cid "Miałeś ukrywać swoją siłę, ale nie aż tak!"

                            if przebranie == 1:
                                luszcz1 "Eeee, eee wszystko to było zgodnie z planem!"

                                cid "Gówno, a nie planem!"
                                cid "Mam cię dość łuszczu!"
                                cid "Zdejmuj ten kostium w tej chwili!"

                                luszcz1 "Eee y eee…"

                            if przebranie == 2:
                                luszcz4 "eee Ziemniak!"

                                cid "Ja ci kurcze dam ziemniak!"
                                cid "Zdejmuj ten kostium w tej chwili!"

                                luszcz4 "Eee y eee…"

                            if przebranie == 3:
                                luszcz3 "Panienka Kunegunda starała się z całych sił, lecz niestety to nie wystarczyło."

                                cid "Kobiety głosu nie mają!"
                                cid "Zdejmuj ten kostium w tej chwili!"

                                luszcz4 "Eee y eee…"

                            cid "Teraz!"

                            scene bg black with fade
                            $ ekin = 1
                            scene bg bal10 with fade

                            show luszcz bal at slightleft
                            show eminem neutral at slightright

                            cid "Zawiodłem się na tobie!"

                            hide eminem
                            
                            luszcz "…"
                            luszcz "pójdę lepiej już stąd…"

                            jump jeden_odpadasz
                        
                        else:
                            if kostka == 2:
                                ram "Mnie wypadła [koscik3]."

                                rem "Rem wyrzuciła [koscik1]..."

                                if przebranie == 1:
                                    luszcz1 "Mwuahaha, a mi wypadła [koscik2]..."

                                    burmistrz "A więc mamy wyniki! Najmniej oczek wyrzuciła Ram, następnie Jaciem Czułsz, a najwyższy wynik uzyskała Rem!"
                                else:
                                    if przebranie == 2:
                                        luszcz4 "[koscik2]..."

                                        burmistrz "A więc mamy wyniki! Najmniej oczek wyrzuciła Ram, następnie Ziemniak, a najwyższy wynik uzyskała Rem!"
                                    else:
                                        luszcz3 "Na mojej kostce znajduje się liczba [koscik2]."

                                        burmistrz "A więc mamy wyniki! Najmniej oczek wyrzuciła Ram, następnie panienka Kunegunda, a najwyższy wynik uzyskała Rem!"
                            
                                rem "O nieee siostrzyczko! To ty miałaś zwyciężyć!"

                                ram "Nie płacz, Rem. Ram doskonale wie, że sobie poradzisz!"

                                rem "Siostrzyczko..."

                                luszcz "(przegrałem...)"
                                luszcz "(Ehhh lepiej już stąd pójdę zanim ktoś mnie jeszcze rozpozna...)"

                                stop music
                                scene bg bal10 with fade
                                play music "audio/music/bal.mp3"
                                $ renpy.music.set_volume(0.25, delay=0.3)

                                if przebranie == 1:
                                    show luszcz okabe at slightleft
                                else:
                                    if przebranie == 2:
                                        show luszcz ziemniak at slightleft
                                    else:
                                        show luszcz maid at slightleft

                                luszcz "(Cid mnie chyba za to zabije)"

                                show eminem neutral at slightright

                                cid "Coś ty odjebał!?"
                                cid "Miałeś ukrywać swoją siłę, ale nie aż tak!"

                                if przebranie == 1:
                                    luszcz1 "Eeee, eee wszystko to było zgodnie z planem!"

                                    cid "Gówno, a nie planem!"
                                    cid "Mam cię dość łuszczu!"
                                    cid "Zdejmuj ten kostium w tej chwili!"

                                    luszcz1 "Eee y eee…"

                                if przebranie == 2:
                                    luszcz4 "eee Ziemniak!"

                                    cid "Ja ci kurcze dam ziemniak!"
                                    cid "Zdejmuj ten kostium w tej chwili!"

                                    luszcz4 "Eee y eee…"

                                if przebranie == 3:
                                    luszcz3 "Panienka Kunegunda starała się z całych sił, lecz niestety to nie wystarczyło."

                                    cid "Kobiety głosu nie mają!"
                                    cid "Zdejmuj ten kostium w tej chwili!"

                                    luszcz4 "Eee y eee…"

                                cid "Teraz!"

                                scene bg black with fade
                                $ ekin = 1
                                scene bg bal10 with fade

                                show luszcz bal at slightleft
                                show eminem neutral at slightright

                                cid "Zawiodłem się na tobie!"

                                hide eminem
                                
                                luszcz "…"
                                luszcz "pójdę lepiej już stąd…"

                                jump jeden_odpadasz
                        
                            else:
                                ram "Mnie wypadła [koscik2]."

                                rem "Rem wyrzuciła [koscik3]!"

                                if przebranie == 1:
                                    luszcz1 "Mwuahaha, a mi wypadła [koscik1]..."

                                    burmistrz "A więc mamy wyniki! Najmniej oczek wyrzuciła Rem, następnie Ram, a najwyższy wynik uzyskał Jaciem Czułsz!"
                                else:
                                    if przebranie == 2:
                                        luszcz4 "[koscik1]..."

                                        burmistrz "A więc mamy wyniki! Najmniej oczek wyrzuciła Rem, następnie Ram, a najwyższy wynik uzyskał Ziemniak!"
                                    else:
                                        luszcz3 "Na mojej kostce znajduje się liczba [koscik1]."

                                        burmistrz "A więc mamy wyniki! Najmniej oczek wyrzuciła Rem, następnie panienka Ram, a najwyższy wynik uzyskał panienka Kunegunda!"
                            
                                rem "O nieee siostrzyczko! Przegrałyśmy!"

                                ram "Hyyy, nie płacz, Rem. Ram doskonale wie jak jest potężna!"

                                rem "Siostrzyczko..."

                                hide rem 
                                hide ram

                                luszcz "(...)"

                                if przebranie == 1:
                                    luszcz1 "Mwuahahahaha, wszystko tak jak zaplanowałem!"

                                    burmistrz "..."

                                    show turniej171

                                    burmistrz "Zawalczy pan teraz z Tanyą na arenie nr 2..."

                                    hide turniej171

                                    luszcz1 "Mwuahahahah..."
                                
                                else:
                                    if przebranie == 2:
                                        luszcz4 "Ziemniak!"

                                        burmistrz "..."

                                        show turniej172

                                        burmistrz "Zawalczy pan teraz z Tanyą na arenie nr 2..."

                                        hide turniej172

                                        luszcz4 "Oki doki"

                                    else:
                                        luszcz3 "Ojejciu, nie spodziewałam się, że uda mi się zwyciężyć."

                                        burmistrz "Gratuluję panienko Kunegundo!"

                                        show turniej173

                                        burmistrz "Zawalczy panienka teraz z Tanyą na arenie nr 2..."

                                        hide turniej173

                                        luszcz3 "Dziękuję Panię burmistrzu."
                                
                                jump tanya_sfight


        label tanya_sfight:
            scene bg bal16 with fade
            if przebranie == 1:
                show luszcz okabe at left
            else:
                if przebranie == 2:
                    show luszcz ziemniak at left
                else:
                    show luszcz maid at left

            show tanya neutral at right

            ""

            if przebranie == 1:
                tanya "Ehhhh, miałam nadzieję, że nie będe musiała, cię już widzieć..."

                luszcz1 "Mwuaahahah! Nie doceniasz mojej potęgi!"

                tanya "Ehhh no i znowu zaczyna..."
                tanya "Pozbędę się ciebie doktorku raz a dobrze!"

            else:
                if przebranie == 2:
                    tanya "Ziemniak!? Nie spodziewałam się, że tak daleko zajdziesz..."

                    luszcz4 "Dobra skalna ziemia, dobry ziemniak, jak to mówił mój dziadek!"

                    tanya "..."
                    tanya "Nadal mi się nie podobasz, ale dam Ci szanse przekonać mnie do siebie w walce!"
                    tanya "Niech zwycięży silniejszy!"

                else:
                    tanya "Ohhh..."

                    luszcz3 "Dzień dobry panienko Tanyo! Mam nadzieję, że stoczymy tutaj wspaniały pojedynek."

                    tanya "Ohhhh, eee tak"
                    tanya "Stoczmy dobry pojedynek..."

            jump speedfight51

        label wygranko_speedfight51:
            $ timer += 15
            play music "audio/music/turniej.mp3"
            scene bg bal16 with fade
            if przebranie == 1:
                show luszcz okabe at left
            else:
                if przebranie == 2:
                    show luszcz ziemniak at left
                else:
                    show luszcz maid at left

            show tanya neutral at right

            if przebranie == 1:
                luszcz1 "Mwuahahaha, nic nie pokona czystej siły ludzkiej schizofrenii!"

                tanya "..."
                tanya "Jak ja cie kurwa nienawidzę!"

                hide tanya

                luszcz1 "..."
                luszcz1 "Mwuahahaha!"
            else:
                if przebranie == 2:
                    tanya "Ehhh, muszę jednak przyznać, że twardy z ciebie ziemniak do zgryzienia!"

                    luszcz4 "..."

                    tanya "Wiesz co? Dam ci mały upominek na przyszłość!"

                    if granat == 0:
                        $ ile_item += 1
                    $ granat += 3
                    "{i}*Granat x 3 został dodany do ekwipunku*{/i}"

                    tanya "Ja mam ich, aż w nadmiarze. Powodzenia w finale!"

                    hide tanya

                    luszcz4 "..."
                    luszcz4 "Jednak nie jest taka zła..."
                    luszcz4 "..."
                else:
                    luszcz3 "Dziękuję za pojedynek, panienko Tanyo. Mam nadzieję, że kiedyś jeszcze razem zawalczymy!"

                    tanya "Ee e tak, wzajemnie"

                    hide tanya 

                    luszcz3 "..."
                    luszcz "(EZZZZZ WYGRAŁEM!!!)"

            luszcz "(Ciekawe z kim zawalczę w finale...)"

            if ram_sf == 1:
                if rem_sf == 1:
                    if faris_sf == 1:
                        # Luszcz1, Faris2
                        if przebranie == 1:
                            show turniej181
                        else:
                            if przebranie == 2:
                                show turniej182
                            
                            else:
                                show turniej183
                    else:
                        # Faris1, Luszcz2
                        if przebranie == 1:
                            show turniej191
                        else:
                            if przebranie == 2:
                                show turniej192
                            
                            else:
                                show turniej193

                else:
                    if faris_sf == 1:
                        # Luszcz1, Faris2
                        if przebranie == 1:
                            show turniej201
                        else:
                            if przebranie == 2:
                                show turniej202
                            
                            else:
                                show turniej203
                    else:
                        # Faris1, luszcz-ram-rem
                        if przebranie == 1:
                            show turniej211
                        else:
                            if przebranie == 2:
                                show turniej212
                            
                            else:
                                show turniej213        

            else:
                if rem_sf == 1:
                    if faris_sf == 1:
                        # Luszcz-faris-ram
                        if przebranie == 1:
                            show turniej221
                        else:
                            if przebranie == 2:
                                show turniej222
                            
                            else:
                                show turniej223

            luszcz "(Prawa ręka NPPB wygrała z Faris!!!)"
            luszcz "(Kurcze, teraz to jej się jeszcze bardziej obawiam...)"
            luszcz "(Pójdę od razu na arenę, by ją sprawdzić przed walką)"

            if ram_sf == 1:
                if rem_sf == 1:
                    if faris_sf == 1:
                        # Luszcz1, Faris2
                        if przebranie == 1:
                            hide turniej181
                        else:
                            if przebranie == 2:
                                hide turniej182
                            
                            else:
                                hide turniej183
                    else:
                        # Faris1, Luszcz2
                        if przebranie == 1:
                            hide turniej191
                        else:
                            if przebranie == 2:
                                hide turniej192
                            
                            else:
                                hide turniej193

                else:
                    if faris_sf == 1:
                        # Luszcz1, Faris2
                        if przebranie == 1:
                            hide turniej201
                        else:
                            if przebranie == 2:
                                hide turniej202
                            
                            else:
                                hide turniej203
                    else:
                        # Faris1, luszcz-ram-rem
                        if przebranie == 1:
                            hide turniej211
                        else:
                            if przebranie == 2:
                                hide turniej212
                            
                            else:
                                hide turniej213        

            else:
                if rem_sf == 1:
                    if faris_sf == 1:
                        # Luszcz-faris-ram
                        if przebranie == 1:
                            hide turniej221
                        else:
                            if przebranie == 2:
                                hide turniej222
                            
                            else:
                                hide turniej223

            jump ola_sfight

        label przegranko_speedfight51:
            $ timer += 15
            play music "audio/music/turniej.mp3"
            scene bg bal16 with fade
            if przebranie == 1:
                show luszcz okabe at left
            else:
                if przebranie == 2:
                    show luszcz ziemniak at left
                else:
                    show luszcz maid at left

            show tanya neutral at right

            if przebranie == 1:
                tanya "CO?! TO BYŁO WSZYSTKO, NA CO CIĘ STAĆ?!"
                tanya "żałosne"

                hide tanya 
                luszcz1 "..."
            else:
                if przebranie == 2:
                    tanya "No, nie powiem, okazałeś się trudniejszym przeciwnikiem niż myślałam!"
                    tanya "Lecz i tak zwycięstwo przypadło mnie!"

                    luszcz4 "..."

                    tanya "Ale, wiesz co? Dam ci mały upominek za tę walkę!"

                    if granat == 0:
                        $ ile_item += 1
                    $ granat += 3
                    "{i}*Granat x 3 został dodany do ekwipunku*{/i}"

                    tanya "Dobra to ja się zbieram, może kiedyś się jeszcze spotkamy!"

                    hide tanya

                    luszcz4 "..."

                else:
                    luszcz3 "Dziękuję za pojedynek, panienko Tanyo. Mam nadzieję, że kiedyś jeszcze razem zawalczymy!"

                    tanya "Ee e tak, wzajemnie"

                    hide tanya 

                    luszcz3 "..."

                    show ram neutral right at center
                    show rem neutral at slightleft
                    rem "Ohhh, tak nam przykro Kunegundo!"
                    rem "Bardzo Ci kibicowaliśmy z siostrzyczką, prawda?"

                    ram "Me śliczne rączki wpełni były oddane dopingowaniu Ciebie"

                    rem "Ale nie przejmuj się, za rok się uda!"
                    rem "Mamy dla ciebie prezencik na pocieszenie, byś się tym, aż tak nie przejmowała!"

                    if cake == 0:
                        $ ile_item += 1
                    $ cake += 1

                    "{i}*Ciasto Truskawkowe zostało dodane do ekwipunku*{/i}"

                    rem "Upiekliśmy je razem z siostrzyczką przed chwilą!"
                    rem "Mam nadzieję, ze będzie ci smakować!"

                    luszcz3 "Dziękuję bardzo, napewno skosztuję."

                    rem "To do zobaczenia panienko Kunegundo! Obyśmy się jeszcze spotkały!"

                    hide ram
                    hide rem

                    luszcz3 "..."

            luszcz "(Przewaliłem...)"
            luszcz "(Cid mnie chyba za to zabije)"

            show eminem neutral at right

            cid "Coś ty odjebał!?"
            cid "Miałeś ukrywać swoją siłę, ale nie aż tak!"

            if przebranie == 1:
                luszcz1 "Eeee, eee wszystko to było zgodnie z planem!"

                cid "Gówno, a nie planem!"
                cid "Mam cię dość łuszczu!"
                cid "Zdejmuj ten kostium w tej chwili!"

                luszcz1 "Eee y eee…"

            if przebranie == 2:
                luszcz4 "eee Ziemniak!"

                cid "Ja ci kurcze dam ziemniak!"
                cid "Zdejmuj ten kostium w tej chwili!"

                luszcz4 "Eee y eee…"

            if przebranie == 3:
                luszcz3 "Panienka Kunegunda starała się z całych sił, lecz niestety to nie wystarczyło."

                cid "Kobiety głosu nie mają!"
                cid "Zdejmuj ten kostium w tej chwili!"

                luszcz4 "Eee y eee…"

            cid "Teraz!"

            scene bg black with fade
            $ ekin = 1
            scene bg bal16 with fade

            show luszcz bal at left
            show eminem neutral at right

            cid "Zawiodłem się na tobie!"

            hide eminem
            
            luszcz "…"
            luszcz "pójdę lepiej już stąd…"
            
            scene bg black with fade
            scene bg bal7 with fade
            play music "audio/music/bal.mp3"
            $ renpy.music.set_volume(0.75, delay=0.3)
            show luszcz bal at center

            luszcz "emmm co, by tu teraz..."

                
        label ola_sfight:
            scene bg bal17 with fade
            if przebranie == 1:
                show luszcz okabe at left
            else:
                if przebranie == 2:
                    show luszcz ziemniak at left
                else:
                    show luszcz maid at left

            ""

            if przebranie == 1:
                luszcz1 "Okej, chyba jeszcze mój przeciwnik nie przybył..."

            else:
                if przebranie == 2:
                    luszcz4 "Okej, chyba jeszcze mój przeciwnik nie przybył..."

                else:
                    luszcz3 "Okej, chyba jeszcze mój przeciwnik nie przybył..."

            nikt "Już jestem!"

            if przebranie == 1:
                luszcz1 "...?"
                luszcz1 "Kto to powiedział?"

            else:
                if przebranie == 2:
                    luszcz4 "...?"
                    luszcz4 "Kto to powiedział?"

                else:
                    luszcz3 "...?"
                    luszcz3 "Kto to powiedział?"
            
            nikt "Ja!"

            show ola neutral at emerge_from_ground

            pause 1.5

            if przebranie == 1:
                luszcz1 "...!?"
                luszcz1 "To ty jesteś tą całą Prawą ręką NBP?"

            else:
                if przebranie == 2:
                    luszcz4 "...!?"
                    luszcz4 "To ty jesteś tą całą Prawą ręką NBP?"

                else:
                    luszcz3 "...!?"
                    luszcz3 "To ty jesteś tą całą Prawą ręką NBP?"
            
            nikt "Tak, to ja jestem prawą ręką Najwyższej Przywódczyni Powstania Bibliotecznego!"
            ola "Ale możesz mi mówić po prostu Ola."

            if przebranie == 1:
                luszcz1 "A więc to ty po cichu pociągasz za sznurki NBP!"
                luszcz1 "Wiedziałem, że powiązania organizacji, aż tak głęboko!"
                luszcz1 "Fuhahaha! Wygląda na to, że nasz finałowy pojedynek będzie miał znacznie większe znaczenie, niż przypuszczałem!"

                ola "..?"

                luszcz1 "Zamilkłaś!? Spokojnie, po walce wszystko mi wyśpiewasz!"

            else:
                if przebranie == 2:
                    luszcz4 "..."
                    luszcz "(Ola...)"
                    luszcz "(Brzmi jak imię jakiegoś warzywa...)"
                    luszcz "(I do tego taka niska...)"
                    luszcz4 "Emmmm jesteś może jakimś warzywem?"

                    ola "Eeee nieee?"

                    luszcz4 "A to nieważne, nie ma tematu"

                    ola "..."

                    luszcz4 "Walczymy?"

                else:
                    luszcz3 "W takim razie, bardzo mnie miło ciebie poznać panienko Olu!"
                    luszcz3 "Ja nazywam się Kunegunda i służę w rezydencji szanownego pana Epsteina."
                    luszcz3 "Mam nadzieję, że stoczymy spektakularny pojedynek."

                    ola "ohhhh, Kunegunda..."

                    luszcz3 "..?"

                    ola "Ahhh, nie nic nic"
                    ola "Stoczmy pojedynek!"
            
            jump speedfight61

        label wygranko_speedfight61:
            $ timer += 15
            play music "audio/music/turniej.mp3"
            scene bg bal17 with fade
            if przebranie == 1:
                show luszcz okabe at left
            else:
                if przebranie == 2:
                    show luszcz ziemniak at left
                else:
                    show luszcz maid at left

            show ola neutral at right

            ""

            show burmistrz neutral zorder 7 at center

            if przebranie == 1:
                burmistrz "A więc zwycięscą turnieju zostaje Jaciem Czułsz - Szalony Naukowiec!"

                luszcz1 "Mwuahahaha, zwycięstwo jest moje!"

                burmistrz "W ramach nagrody otrzyma on uścick prezesa federacji walk clash royal, czyli mnie!"

                show burmistrz neutral at slightleft

                burmistrz "Gratuluję!"

                show burmistrz neutral at center

                burmistrz "I serdecznie zapraszam wszystkich zebranych na drugą edycje, która odbędzie się pewnie za jakiś rok czy coś!"
                burmistrz "Można się rozejść!"

                hide burmistrz

            else:
                if przebranie == 2:
                    burmistrz "A więc zwycięscą turnieju zostaje Wspaniały Ziemniak!"

                    luszcz4 "Ziemniak!"

                    burmistrz "W ramach nagrody otrzyma on uścick prezesa federacji walk clash royal, czyli mnie!"

                    show burmistrz neutral at slightleft

                    burmistrz "Gratuluję!"

                    show burmistrz neutral at center

                    burmistrz "I serdecznie zapraszam wszystkich zebranych na drugą edycje, która odbędzie się pewnie za jakiś rok czy coś!"
                    burmistrz "Można się rozejść!"

                    hide burmistrz

                else:
                    burmistrz "A więc zwycięscą turnieju zostaje Pokójówka Kunegunda!"

                    luszcz1 "Dziękuję serdecznie Burmistrzowi, moim przeciwniką oraz całej publiczności za możliwość bycia w tym miejscu..."

                    burmistrz "W ramach nagrody otrzyma ona uścick prezesa federacji walk clash royal, czyli mnie!"

                    show burmistrz neutral at slightleft

                    burmistrz "Gratuluję!"

                    show burmistrz neutral at center

                    burmistrz "I serdecznie zapraszam wszystkich zebranych na drugą edycje, która odbędzie się pewnie za jakiś rok czy coś!"
                    burmistrz "Można się rozejść!"

                    hide burmistrz
            
            if przebranie == 1:
                luszcz1 "..."

                ola "Ej mógłbyś ze mną pójść gdzieś na chwilkę?"

                luszcz1 "Ja?"

                ola "tak"

                luszcz1 "..."
                luszcz1 "no okej"
            else:
                if przebranie == 2:
                    luszcz2 "..."

                    ola "Ej mógłbyś ze mną pójść gdzieś na chwilkę?"

                    luszcz4 "Ja?"

                    ola "tak"

                    luszcz4 "..."
                    luszcz4 "no okej"

                else:
                    luszcz3 "..."

                    show ram neutral right at center
                    show rem neutral at slightleft
                    rem "Ohhh, zwyciężyłaś Kunegundo!"
                    rem "Bardzo Ci kibicowaliśmy z siostrzyczką, prawda?"

                    ram "Me śliczne rączki wpełni były oddane dopingowaniu Ciebie"

                    rem "Byłaś wspaniała!"
                    rem "Zrobiliśmy dla ciebie nawet taki mały prezencik z okazji zwycięstwa w turnieju!"

                    if cake == 0:
                        $ ile_item += 1
                    $ cake += 1

                    "{i}*Ciasto Truskawkowe zostało dodane do ekwipunku*{/i}"

                    rem "Upiekliśmy je razem z siostrzyczką przed chwilą!"
                    rem "Mam nadzieję, ze będzie ci smakować!"

                    luszcz3 "Dziękuję bardzo, napewno skosztuję."

                    rem "To do zobaczenia panienko Kunegundo! Obyśmy się jeszcze spotkały!"

                    hide ram
                    hide rem

                    ola "..."
                    ola "Mógłabyś ze mną pójść gdzieś na chwilkę?"

                    luszcz3 "Jeżeli panienka sobie tak życzy."
            
            scene bg bal10 with fade
            play music "audio/music/bal.mp3"
            $ renpy.music.set_volume(0.25, delay=0.3)

            show ola neutral at slightright

            if przebranie == 1:
                show luszcz okabe at slightleft

                ola "..."
                ola "Ty nie jesteś Gerwazym prawda?"

                luszcz1 "..."

            else:
                if przebranie == 1:
                    show luszcz ziemniak at left

                    ola "..."
                    ola "Ty nie jesteś Gerwazym prawda?"

                    luszcz4 "..."
                else:
                    show luszcz maid at slightleft

                    ola "..."
                    ola "Ty nie jesteś Gerwazym prawda?"

                    luszcz3 "..."
            
            ola "Dołączyłam do tego turnieju, bo zauważyłam, że jeden z uczestników ukrywa się pod fałszywą tożsamością"
            ola "I wiedziałam, że szansa była niewielka, ale i tak postanowiłam wziąść udział, by sprawdzić czy to niej jest Gerwazy..."
            ola "Ale ty nie jesteś Gerwazym prawda?"
            ola "Kim ty jesteś?"

            if przebranie == 1:
                luszcz1 "Jestem Szalonym Naukowcem, który..."

            else:
                if przebranie == 1:
                    luszcz4 "Jam jest Ziemniak z pola Grzegrzóła..."

                else:
                    luszcz3 "Jestem pokojówką Kunegundą i pracuję w rezydencji szanownego Pana Jeff..."

            ola "..."

            luszcz "(Ehhhh)"

            luszcz "Jestem Maciej Łuszcz i jestem zwykłym Skałaninem"
            luszcz "Jak dasz mi chwilę prywatności to zdejmę ten głupi kostium!"

            ola "Ahhh, tak już"

            scene bg black with fade
            $ ekin = 1
            scene bg bal10 with fade

            show luszcz bal at slightleft
            show ola neutral at slightright

            ola "Ohhh, czyli naprawdę nim nie jesteś..."
            ola "A nie widziałeś go może w takim razie?"

            if gerwazy1 == 1:
                $ ola1 = 1
                $ gerwazy1 = 2
                luszcz "Eee, nie nie widzia....."
                luszcz "Choć teraz jak myślę to pamiętam, że ktoś schodził do piwnicy"
                luszcz "Może to był on..."

                ola "Piwnicy? Trochę dziwnę, ale nie zaszkodzi sprawdzić!"
                ola "Dzięki za info"
                ola "Aaaaa i jakbyś się coś jeszcze dowiedział o Gerwazym to przekaż to mnie, dobrze?"

                luszcz "Dobrze, przekażę!" 
                
            else:
                if gerwazy1 == 2:
                    $ ola1 = 2
                    luszcz "Spotkałem już takich 2 gości i powiedziałem im, że widziałem jak ktoś schodził do piwnicy"

                    ola "Oooo! To pewnie Michałek i Marian byli..."
                    ola "Pójdę z nimi w takim razie poszukać w piwnicy!"
                    ola "Dzięki za info"
                    ola "Aaaaa i jakbyś się coś jeszcze dowiedział o Gerwazym to przekaż to mnie, albo Michał.... albo może jednak lepiej mnie!"

                    luszcz "Dobrze, przekażę!"
              
                else:
                    if gerwazy1 == 0 and angelina1 > 0:
                        $ ola1 = 2
                        luszcz "Już mnie o to pytało takich dwóch ziomków, ale niestety nie widziałem Gerwazego nigdzie..."

                        ola "Oooo! To pewnie Michałek i Marian byli..."
                        ola "No cóż, jak niewidziałeś to nie twoja wina"
                        ola "..."
                        ola "To ja już pójdę..."
                        ola "Aaaaa i jakbyś się coś dowiedział o Gerwazym to przekaż to mnie, albo Michał.... albo może jednak lepiej mnie!"

                        luszcz "Dobrze, przekażę!"

                    else:
                        $ ola1 = 2
                        luszcz "Przepraszam, ale niestety nikogo nie widziałem..."

                        ola "..."
                        ola "No cóż, jak niewidziałeś to nie twoja wina"
                        ola "To ja już pójdę..."
                        ola "Aaaaa i jakbyś się coś dowiedział o Gerwazym to przekaż to mnie, dobrze?"

                        luszcz "Dobrze, przekażę!"

            hide ola

            luszcz "..."

            show eminem neutral at slightright

            cid "Łuszczu byłeś wspaniały! Naprawdę wspaniały!"
            cid "Sam, bym lepiej nie wypadł!"

            luszcz "..."

            cid "Zarobiłem na zakłądach kupe siana i wiesz co? Dam ci nawet w nagrodę trochę!"

            $ money += 1
            "{i}*1 Portfel został dodany do ekwipunku*{/i}"

            cid "To dla ciebie!"
            cid "Baw się teraz do woli, tylko wszystkiego nie przepij!"

            hide eminem
            
            luszcz "…"
            luszcz "Ciekawę czy on wie, ze mamy w Skalę taką inflację, że ja za to co najwyżej kebaba kupię..."
            luszcz "Ehhh, pójdę lepiej już stąd…"

            scene bg black with fade
            scene bg bal7 with fade
            play music "audio/music/bal.mp3"
            $ renpy.music.set_volume(0.75, delay=0.3)
            show luszcz bal at center

            luszcz "emmm co, by tu teraz..."
        
        label przegranko_speedfight61:
            $ timer += 15
            play music "audio/music/turniej.mp3"
            scene bg bal17 with fade
            if przebranie == 1:
                show luszcz okabe at left
            else:
                if przebranie == 2:
                    show luszcz ziemniak at left
                else:
                    show luszcz maid at left

            show ola neutral at right

            ""

            show burmistrz neutral zorder 7 at center
            burmistrz "A więc zwycięscą turnieju zostaje Ola - Prawa ręka najwyższej przywódczyni powstania bibliotecznego!"

            ola "..."

            burmistrz "W ramach nagrody otrzyma ona uścick prezesa federacji walk clash royal, czyli mnie!"

            show burmistrz neutral right at slightright

            burmistrz "Gratuluję!"

            show burmistrz neutral right at center

            burmistrz "I serdecznie zapraszam wszystkich zebranych na drugą edycje, która odbędzie się pewnie za jakiś rok czy coś!"
            burmistrz "Można się rozejść!"

            hide burmistrz

            if przebranie == 1:
                luszcz1 "..."

                ola "Ej mógłbyś ze mną pójść gdzieś na chwilkę?"

                luszcz1 "Ja?"

                ola "tak"

                luszcz1 "..."
                luszcz1 "no okej"
            else:
                if przebranie == 2:
                    luszcz2 "..."

                    ola "Ej mógłbyś ze mną pójść gdzieś na chwilkę?"

                    luszcz4 "Ja?"

                    ola "tak"

                    luszcz4 "..."
                    luszcz4 "no okej"

                else:
                    luszcz3 "..."

                    show ram neutral right at center
                    show rem neutral at slightleft
                    rem "Ohhh, tak nam przykro Kunegundo!"
                    rem "Bardzo Ci kibicowaliśmy z siostrzyczką, prawda?"

                    ram "Me śliczne rączki wpełni były oddane dopingowaniu Ciebie"

                    rem "Ale nie przejmuj się, za rok się uda!"
                    rem "Mamy dla ciebie prezencik na pocieszenie, byś się tym, aż tak nie przejmowała!"

                    if cake == 0:
                        $ ile_item += 1
                    $ cake += 1

                    "{i}*Ciasto Truskawkowe zostało dodane do ekwipunku*{/i}"

                    rem "Upiekliśmy je razem z siostrzyczką przed chwilą!"
                    rem "Mam nadzieję, ze będzie ci smakować!"

                    luszcz3 "Dziękuję bardzo, napewno skosztuję."

                    rem "To do zobaczenia panienko Kunegundo! Obyśmy się jeszcze spotkały!"

                    hide ram
                    hide rem

                    ola "..."
                    ola "Mógłabyś ze mną pójść gdzieś na chwilkę?"

                    luszcz3 "Jeżeli panienka sobie tak życzy."
            
            scene bg bal10 with fade
            play music "audio/music/bal.mp3"
            $ renpy.music.set_volume(0.25, delay=0.3)

            show ola neutral at slightright

            if przebranie == 1:
                show luszcz okabe at slightleft

                ola "..."
                ola "Ty nie jesteś Gerwazym prawda?"

                luszcz1 "..."

            else:
                if przebranie == 1:
                    show luszcz ziemniak at left

                    ola "..."
                    ola "Ty nie jesteś Gerwazym prawda?"

                    luszcz4 "..."
                else:
                    show luszcz maid at slightleft

                    ola "..."
                    ola "Ty nie jesteś Gerwazym prawda?"

                    luszcz3 "..."
            
            ola "Dołączyłam do tego turnieju, bo zauważyłam, że jeden z uczestników ukrywa się pod fałszywą tożsamością"
            ola "I wiedziałam, że szansa była niewielka, ale i tak postanowiłam wziąść udział, by sprawdzić czy to niej jest Gerwazy..."
            ola "Ale ty nie jesteś Gerwazym prawda?"
            ola "Kim ty jesteś?"

            if przebranie == 1:
                luszcz1 "Jestem Szalonym Naukowcem, który..."

            else:
                if przebranie == 1:
                    luszcz4 "Jam jest Ziemniak z pola Grzegrzóła..."

                else:
                    luszcz3 "Jestem pokojówką Kunegundą i pracuję w rezydencji szanownego Pana Jeff..."

            ola "..."

            luszcz "(Ehhhh)"

            luszcz "Jestem Maciej Łuszcz i jestem zwykłym Skałaninem"
            luszcz "Jak dasz mi chwilę prywatności to zdejmę ten głupi kostium!"

            ola "Ahhh, tak już"

            scene bg black with fade
            $ ekin = 1
            scene bg bal10 with fade

            show luszcz bal at slightleft
            show ola neutral at slightright

            ola "Ohhh, czyli naprawdę nim nie jesteś..."
            ola "A nie widziałeś go może w takim razie?"

            if gerwazy1 == 1:
                $ ola1 = 1
                $ gerwazy1 = 2
                luszcz "Eee, nie nie widzia....."
                luszcz "Choć teraz jak myślę to pamiętam, że ktoś schodził do piwnicy"
                luszcz "Może to był on..."

                ola "Piwnicy? Trochę dziwnę, ale nie zaszkodzi sprawdzić!"
                ola "Dzięki za info"
                ola "Aaaaa i jakbyś się coś jeszcze dowiedział o Gerwazym to przekaż to mnie, dobrze?"

                luszcz "Dobrze, przekażę!" 
                
            else:
                if gerwazy1 == 2:
                    $ ola1 = 2
                    luszcz "Spotkałem już takich 2 gości i powiedziałem im, że widziałem jak ktoś schodził do piwnicy"

                    ola "Oooo! To pewnie Michałek i Marian byli..."
                    ola "Pójdę z nimi w takim razie poszukać w piwnicy!"
                    ola "Dzięki za info"
                    ola "Aaaaa i jakbyś się coś jeszcze dowiedział o Gerwazym to przekaż to mnie, albo Michał.... albo może jednak lepiej mnie!"

                    luszcz "Dobrze, przekażę!"
              
                else:
                    if gerwazy1 == 0 and angelina1 > 0:
                        $ ola1 = 2
                        luszcz "Już mnie o to pytało takich dwóch ziomków, ale niestety nie widziałem Gerwazego nigdzie..."

                        ola "Oooo! To pewnie Michałek i Marian byli..."
                        ola "No cóż, jak niewidziałeś to nie twoja wina"
                        ola "..."
                        ola "To ja już pójdę..."
                        ola "Aaaaa i jakbyś się coś dowiedział o Gerwazym to przekaż to mnie, albo Michał.... albo może jednak lepiej mnie!"

                        luszcz "Dobrze, przekażę!"

                    else:
                        $ ola1 = 2
                        luszcz "Przepraszam, ale niestety nikogo nie widziałem..."

                        ola "..."
                        ola "No cóż, jak niewidziałeś to nie twoja wina"
                        ola "To ja już pójdę..."
                        ola "Aaaaa i jakbyś się coś dowiedział o Gerwazym to przekaż to mnie, dobrze?"

                        luszcz "Dobrze, przekażę!"

            hide ola

            luszcz "..."
            luszcz "(Cid mnie chyba zabije za to, że przegrałem w finale...)"

            show eminem neutral at slightright

            cid "Coś ty odjebał!?"
            cid "Miałeś ukrywać swoją siłę, ale nie aż tak!"

            luszcz "Eee eee eeee, ale..."

            cid "żadne kurwa, ale!"
            cid "Zawiodłem się na tobie!"

            hide eminem
            
            luszcz "…"
            luszcz "pójdę lepiej już stąd…"

            scene bg black with fade
            scene bg bal7 with fade
            play music "audio/music/bal.mp3"
            $ renpy.music.set_volume(0.75, delay=0.3)
            show luszcz bal at center

            luszcz "emmm co, by tu teraz..."
        
        label jeden_odpadasz:
            scene bg black with fade
            scene bg bal7 with fade
            play music "audio/music/bal.mp3"
            $ renpy.music.set_volume(0.75, delay=0.3)
            show luszcz bal at center

            luszcz "emmm co, by tu teraz..."

    label btask6:
        # Handel Bronią
        $ btask6 = 1
        stop music
        scene bg black with fade
        scene bg bal2 with fade
        $ timer += 15
        play music "audio/music/bal.mp3"
        $ renpy.music.set_volume(0.5, delay=0.3)
        show luszcz bal at slightleft

        luszcz "Dobra, tutaj mieliśmy się spotkać"
        luszcz "Tylko gdzie jest żyd?"
        luszcz "..."
        luszcz "Mam pomysł..."
        luszcz "Zobaczmy co mam w portfelu..."

        play sound "audio/sfx/coins.mp3"

        luszcz "Ohhhh nieeee, moje drobne wypadły z porfela..."

        show zyd monety at center

        zyd "Wooof, wooof!"
        zyd "Mniam, mniam, niaam niam"
        
        show zyd neutral right at slightright

        zyd "Ohhh, pychotka!"

        luszcz "..."

        zyd "O cześć Łuszczu, jednak przyszedłeś!"
        zyd "Myślałem, że się obrazisz jak małe palestińskie dziecko po wymordowaniu mu rodziców"

        luszcz "..."
        luszcz "nie jestem dzieckiem!"

        zyd "Tak, tak, wiem, wiem"
        zyd "Nie mamy teraz czasu na kłótnię!"
        zyd "Za minutę przed budynkiem pojawi się sprzedawca broni z którym dobijesz deala"

        luszcz "za minute!?"

        show zyd neutral right at center

        zyd "Masz tutaj 20 tysięcy portfeli zaliczki w gotówce i weź tą słuchawkę"

        $ money += 20000
        "{i}*20.000 Portfeli zostało dodane do ekwipunku*{/i}"

        luszcz "i, iilee..?"

        show zyd neutral right at slightright

        zyd "będę ci wydawał przez nią polecenia"
        zyd "Liczę na ciebie Łuszczu!"

        hide zyd 
        show luszcz bal at center

        luszcz "..."
        luszcz "I co teraz, co teraz, co teraz!?"
        luszcz "Muszę się spotkać z handarzem bronią, muszę się spotkać z handarzem bronią, muszę się spotkać z handarzem bronią!"
        luszcz "chyba że..."
        luszcz "mam przy sobie 20.000 portfeli..."

        label zelchoice:
            menu:
                "{b}Ucieknij z pieniędzmi{/b}":
                    luszcz "Pierdolę to wszystko!"
                    luszcz "Jebać Skałe, jebać żyda i jebać wszystkich!"
                    luszcz "jebać, jebać, jebać!"
                    luszcz "Wyjeżdżam do Nowej Zelandii i elo"
                    $ ekin = 0
                    hide screen clock
                    stop music
                    scene bg black with fade
                    "{i}*9 miesięcy później*{/i}"
                    scene bg nowa_zelandia with fade
                    show luszcz siedzi at left
                    play music "audio/music/wiatr.mp3"

                    luszcz "Ahhh… ówielbiam siedzieć z rana w mojej rezydencji i obserwować piękny widok za oknem, popijając herbatkę."
                    luszcz "Ohhh… jak ja kocham Nową Zelandię."
                    luszcz "Jest taka zielona…"
                    luszcz "I jej ukształtowanie geograficzne jest takie urocze…"
                    luszcz "Nigdy już jej nie zostawie dla mieszkania w Skale."
                    luszcz "A zwierzątka…"
                    luszcz "Zwierzątka są takie kochane…"
                    luszcz "Karzde jest takie inne, jak gdyby w gdzieś w okolicy znajdował się portal wpószczający istoty z innyh uniwersów."
                    luszcz "Wszystkie mają też dziwne łacińskie nazwy kturych nie potrafię się naóczyć"
                    luszcz "Ale to jest jakby okej."
                    luszcz "Dzięki temu czuję się jakbym karzdego dnia poznawał je na nowo."
                    luszcz "Co pozwala mi terz uczyć się od nich kolejnych mondrości które sprawiają, że mogę nazywać się Mędrcem znad jeziora."
                    luszcz "Jest jednak jedno zwierzę którego szczerze nienawidzę."
                    luszcz "Meszki…"
                    luszcz "Sama myśl o nich sprawia, że zaczynam się drapać. A niechciałbym się zranić."
                    luszcz "Całe szczęście że kupiłem sprej przeciwowadowy."
                    luszcz "…"   

                    play sound "audio/sfx/doorbell.mp3"
                    "{i}Bim Bom{/i}"

                    luszcz "O kurde, ktoś do mnie przyszedł."

                    play sound "audio/sfx/doorbell.mp3"
                    "{i}Bim Bom{/i}"

                    luszcz "Każdy zawsze dzwoni trzy razy, żeby się upewnić, że usłyszałem."

                    play sound "audio/sfx/doorbell.mp3"
                    "{i}Bim Bom{/i}"

                    luszcz "Fajnie by było jakby wymyślili takie dzwonki, który nie rozwalają moich ószu."

                    play sound "audio/sfx/doorbell.mp3"
                    "{i}Bim Bom{/i}"

                    luszcz "Ojej… jak bije więcej razy to znaczy, że komuś bardzo zależy…"

                    play sound "audio/sfx/doorbell.mp3" 
                    "{i}Bim Bom{/i}"

                    luszcz "Pięć uderzeń to kurier…"

                    play sound "audio/sfx/doorbell.mp3" 
                    "{i}Bim Bom{/i}"

                    luszcz "Sześć to dostawca pizzy…"

                    play sound "audio/sfx/doorbell.mp3" 
                    "{i}Bim Bom{/i}"

                    luszcz "Siedem ogłasza przyjazd policji…"

                    play sound "audio/sfx/doorbell.mp3" 
                    "{i}Bim Bom{/i}"

                    luszcz "Osiem to sąsiad…"

                    play sound "audio/sfx/doorbell.mp3" 
                    "{i}Bim Bom{/i}"

                    luszcz "Dziewięć to małpa…"

                    "{i}...{/i}"

                    luszcz "A dziesięć to…?"

                    "{i}...{/i}"

                    play sound "audio/sfx/doorbell.mp3" 

                    $ renpy.pause(0.3)

                    play music "audio/music/israel.mp3"

                    show mosad3 at right
                    show mosad4 at slightright
                    show mosad5 at center

                    mosad "Dziesięć to najazd Mosadu, durniu!"

                    show luszcz neutral at left

                    luszcz "Aaaaghhh, jak mnie tu znaleźliście?"

                    mosad "Myślałeś, że po okradnięciu państwa Izrael i całego narodu żydowskiego nie będziemy ciebie szukać, aż do śmierci?"

                    luszcz "Ale, ale, ale..."

                    mosad "To twój koniec, Panie Łuszczu!"

                    hide mosad5
                    show mosad6 at center
                    show luszcz strzal
                    stop music
                    play sound "audio/sfx/gun.mp3"
                    with vpunch
                    scene bg black
                    $ renpy.pause(1.5)
                    scene deadend2 with fade
                    play music "audio/music/deadend.mp3"
                    $ renpy.pause(2.0)
                    $ choice_position = 550
                    menu:
                        "{b}Wczytaj punkt kontrolny{/b}":
                            stop music
                            scene bg black with fade
                            $ choice_position = 405
                            $ ekin = 1
                            show screen clock
                            scene bg bal2 with fade
                            play music "audio/music/bal.mp3"
                            $ renpy.music.set_volume(0.5, delay=0.3)
                            show luszcz bal at center
                            jump zelchoice

                        "{b}Wróć do menu{/b}":
                            $ choice_position = 405
                            $ ekin = 1
                            show screen clock
                            return


                "{b}Spotkaj się z handlarzem bronią{/b}":
                    luszcz "spokojnie łuszczu, spokojnie"
                    luszcz "dasz rade!"
                    luszcz "wyjdziesz teraz na zewnątrz i spotkasz się z handlarzem bronią, który napewno ciebie nie zabije jak cokolwiek mu si tobie nie spodoba"
                    luszcz "do boju!"

                    scene bg bal1 with fade
                    play music "audio/music/bal.mp3"
                    $ renpy.music.set_volume(0.25, delay=0.3)
                    show luszcz bal at slightleft

                    luszcz "Gdzie on jest? Mówiłeś że tu będzie!"

                    zyd "~poszukaj dokładnie, nie jest zbyt duży~"

                    luszcz "~no, ale chyba bym fo zobaczył cnie?~"

                    nikt "Przepraszam, ale szuka Pan kogoś?"

                    luszcz "Tak, handlarza bronią, widział go pan?"

                    show grzesiu neutral right at slightright

                    grzes "Ohhh, to świetnie się składa, gdyż to ja nim jestem."

                    if grzegorz == 2 and kazuma_social_link == 100:
                        luszcz "Ty gnoju, ty zabiłeś Kazumę!"

                        grzes "Sory Łuszczu, ale biznes to biznes"

                        zyd "~Uspokój się Łuszczu, co się stało to się nie odstanie~"

                        luszcz "~On zabił Kazumę!~"

                        zyd "~Nie mam pojęcia kim jest Kazuma, ale wiem, że my MUSIMY dopiąć ten deal~"
                        zyd "~Jesteś ze mną czy nie?~"

                        luszcz "~ehhh jestem, jestem~"

                        zyd "~No to teraz się skup i zapytaj go gdzie towar~"

                        luszcz "Ehhh, nie myśl, że ci wybaczyłem, ale muszę pilnie dopiąć ten deal"
                        luszcz "Gdzie jest towar?"

                    else:
                        if grzegorz == 2 and kazuma_social_link > 100:
                            luszcz "Ty gnoju, ty postrzeliłeś Kazumę!"

                            grzes "Sory Łuszczu, ale biznes to biznes"

                            zyd "~Uspokój się Łuszczu, co się stało to się nie odstanie~"

                            luszcz "~On postrzelił kazumę!~"

                            zyd "~Łuszczu, my MUSIMY dopiąć ten deal~"
                            zyd "~Jesteś ze mną czy nie?~"

                            luszcz "~ehhh jestem, jestem~"

                            zyd "~No to teraz się skup i zapytaj go gdzie towar~"

                            luszcz "Ehhh, nie myśl, że ci wybaczyłem, ale muszę pilnie dopiąć ten deal"
                            luszcz "Gdzie jest towar?"

                        else:
                            if grzegorz == 3:
                                luszcz "Mogłem się spodziewać, ze to ty jesteś handlarzem bronią..."

                                grzes "biznes to biznes"

                                luszcz "Ehhhh, mam nadzieję tylko, że mnie nie oszukasz"
                                luszcz "Gdzie jest towar?"
                            
                            else:
                                luszcz "Grzegoż co ty tu robisz?!"

                                grzes "Pracuję, nie widać?"

                                luszcz "Dopiero co Cię wyłowiłem z jeziora, a ty już masz pracę!?"
                                luszcz "Ohhhh, jestem z Ciebie taki dumny!"

                                grzes "..."
                                
                                luszcz "To gdzie jest towar?"
                    
                    grzes "Ciiii!"
                    grzes "Nie tutaj, nie tutaj!"
                    grzes "Udajmy się w bardziej ustronne miejsce"

                    $ timer += 15
                    stop music
                    scene bg black with fade
                    scene bg bal18 with fade
                    play music "audio/music/nocek.mp3"

                    show luszcz bal at left
                    show grzesiu krzeslo at right

                    grzes "Tu będzie dobrze"

                    luszcz "..."

                    $ negocjacje_cena = 140000
                    $ negocjacje_grzes = 3

                    grzes "Zacząłem ostatnio węszyć i dokopałem się do pewnych interesujących informacji"
                    grzes "Wielu ludzią zależy na tym, abyś nie otrzymał tego towaru"
                    grzes "I są to ludzie u samych szczytów krakowskiej władzy, którzy są w stanie wyłożyć grubą forsę, by ta broń do ciebie nie dotarła"
                    grzes "Lecz jestem dobroduszny i jestem ci wstanie sprzedać te 50 tysięcy karabinów, lecz nie za taką cenę"
                    grzes "140 tysięcy portfeli, tyle chcę"

                    zyd "~140 tysięcy!? To 2 razy więcej niż się umawialiśmy!~"
                    zyd "~Łuszczu, musisz wynegocjować niższą cenę! Więcej niż 100 tysięcy nie ma szans, byśmy byli wstanie zapłacić!~"

                    luszcz "Eeeee..."

                    play music "audio/music/negocjacje.mp3"

                    menu:
                        "{b}Powiedz, że umawialiście się na inną kwotę.(-7.000💰) - 85%%{/b}":
                            luszcz "Grzegorz! Nie na to się umawialiśmy!!!"

                            $ kostka = renpy.random.randint(1, 100)

                            if kostka <= 85:
                                grzes "Ehhh, wiem, że to nie eleganckie tak zmieniać cenę na ostatniej prostej..."

                                $ negocjacje_cena -= 7000

                                grzes "[format(negocjacje_cena, ',').replace(',', '.')]💰, do tylu mogę spóścić"

                            else:
                                grzes "Biznes to biznes, co poradzę"

                                luszcz "..."

                                show grzesiu zly1
                                $ negocjacje_grzes -= 1

                                "{i}*Grześ lekko się poddenerwował*{/i}"

                        "{b}Udawaj, że źle usłyszałeś cenę.(-15.000💰) - 50%%{/b}":
                            luszcz "POWIEDZIAŁEŚ 125.000💰?"

                            $ kostka = renpy.random.randint(1, 100)

                            if kostka <= 50:
                                $ negocjacje_cena -= 15000

                                grzes "Nie to powiedziałem, ale niech ci już będzie te [format(negocjacje_cena, ',').replace(',', '.')]💰"
                            
                            else:
                                grzes "POWIEDZIAŁEM [format(negocjacje_cena, ',').replace(',', '.')]💰!"

                                show grzesiu zly1
                                $ negocjacje_grzes -= 1

                                "{i}*Grześ lekko się poddenerwował*{/i}"

                        "{b}Zapytaj, czy przypadkiem nie pomylił się o jedno zero.(-126.000💰) - 0.1%%{/b}":
                            luszcz "Nie pomyliłeś się przypadkiem o jedno zero?"

                            grzes "nie"

                            luszcz "..."

                            show grzesiu zly1
                            $ negocjacje_grzes -= 1

                            "{i}*Grześ lekko się poddenerwował*{/i}"

                        "{b}Powołaj się na papieża.(-22.000💰) - 30%%{/b}" if ziemia > 0:
                            luszcz "Grzegorz! Po tej ziemi stąpał kiedyś Jan Paweł II !!!"
                            luszcz "Rozumiesz to!?"
                            luszcz "I ty chcesz w tym miejscu zrobić mi takie świnstwo!?"

                            $ kostka = renpy.random.randint(1, 100)

                            if kostka <= 30:
                                $ negocjacje_cena -= 22000

                                grzes "..."
                                grzes "zszokowałeś mnie tym trochę"
                                grzes "..."

                                grzes "Dobra, na cześć papieża obniżę cenę do [format(negocjacje_cena, ',').replace(',', '.')]💰"
                            
                            else:
                                grzes "A ile dywizji ma papież?"
                                
                                luszcz "..."

                                show grzesiu zly1
                                $ negocjacje_grzes -= 1
                                
                                "{i}*Grześ lekko się poddenerwował*{/i}"
                    
                    menu:
                        "{b}Przypomnij mu o kto go wyłowił z jeziora.(-5.000💰) - 90%%{/b}":
                            luszcz "Nie pamietasz już kto cię wyłowił z jeziora?"
                            luszcz "Gdyby nie ja to mógłbyś tam nawet umrzeć!"

                            $ kostka = renpy.random.randint(1, 100)

                            if kostka <= 90:
                                $ negocjacje_cena -= 5000

                                grzes "..."
                                grzes "Jest w tych słowach trochę prawdy"
                                grzes "Za stare dobre czasy dam ci obniżkę do [format(negocjacje_cena, ',').replace(',', '.')]💰"

                            else:
                                grzes "Nie obchodzi mnie to"
                                grzes "Biznes to biznes i ja ceny nie obniżę!"

                                luszcz "..."

                                if negocjacje_grzes == 3:
                                    show grzesiu zly1
                                    $ negocjacje_grzes -= 1

                                    "{i}*Grześ lekko się poddenerwował*{/i}"
                                
                                else:
                                    show grzesiu zly2
                                    $ negocjacje_grzes -= 1

                                    "{i}*Grześ mocno się zdenerwował*{/i}"

                        "{b}Udawaj, że wcale ci nie zależy.(-10.000💰) - 60%%{/b}":
                            luszcz "Wiesz co? Tak w sumie jak teraz myślę to ja nie potrzebuję tej broni"
                            luszcz "Mamy w skale fabryki to sami sobie wyprodukujemy"
                            luszcz "A jak nie to kupimy z Jordanowa, z którym mamy świetne relacje!"

                            $ kostka = renpy.random.randint(1, 100)

                            if kostka <= 60:
                                $ negocjacje_cena -= 10000

                                grzes "dobra, dobra widzę, że masz alternatywy"
                                grzes "[format(negocjacje_cena, ',').replace(',', '.')]💰, za tyle ci sprzedam!"

                            else:
                                grzes "Taaa? No to dajesz!"

                                luszcz "..."

                                if negocjacje_grzes == 3:
                                    show grzesiu zly1
                                    $ negocjacje_grzes -= 1

                                    "{i}*Grześ lekko się poddenerwował*{/i}"
                                
                                else:
                                    show grzesiu zly2
                                    $ negocjacje_grzes -= 1

                                    "{i}*Grześ mocno się zdenerwował*{/i}"

                        "{b}Spróbuj wzbudzić w nim litość.(-20.000💰) - 25%%{/b}":
                            luszcz "Grzegorz proszę, ja potrzebuję tej broni!"
                            luszcz "Plis, plis, plis obniż tą cenę trochę!"

                            $ kostka = renpy.random.randint(1, 100)

                            if kostka <= 25:
                                $ negocjacje_cena -= 20000

                                grzes "..."
                                grzes "WIesz co? Mam dziś dobry dzień, więc obniżę ci do [format(negocjacje_cena, ',').replace(',', '.')]💰"

                            else:
                                grzes "komiczne"
                                grzes "jeszcze, może ci za darmo oddasm, bo ładnie prosisz!?"
                                grzes "Nie ma huja!"

                                luszcz "..."

                                if negocjacje_grzes == 3:
                                    show grzesiu zly1
                                    $ negocjacje_grzes -= 1

                                    "{i}*Grześ lekko się poddenerwował*{/i}"
                                
                                else:
                                    show grzesiu zly2
                                    $ negocjacje_grzes -= 1

                                    "{i}*Grześ mocno się zdenerwował*{/i}"

                        "{b}Powołaj się na bilbie.(-30.000💰) - 20%%{/b}" if biblia == 1:
                            luszcz "„Miłość pieniędzy jest korzeniem wszelkiego zła”. (1 Tm 6,10)"

                            $ kostka = renpy.random.randint(1, 100)

                            if kostka <= 20:
                                $ negocjacje_cena -= 30000

                                grzes "Hmmmm, może coś jest w tych słowach..."
                                grzes "Nie jestem pewien więc narazie dam ci jedynie zniżkę do [format(negocjacje_cena, ',').replace(',', '.')]💰"

                            else:
                                grzes "Powiedział kiedyś jeden biedak do drugiego."

                                luszcz "..."

                                if negocjacje_grzes == 3:
                                    show grzesiu zly1
                                    $ negocjacje_grzes -= 1

                                    "{i}*Grześ lekko się poddenerwował*{/i}"
                                
                                else:
                                    show grzesiu zly2
                                    $ negocjacje_grzes -= 1

                                    "{i}*Grześ mocno się zdenerwował*{/i}"
                        
                        "{b}Zaakceptuj ofertę.([format(negocjacje_cena, ',').replace(',', '.')]💰){/b}":
                            grzes "Nooo, to ustalona kwota to [format(negocjacje_cena, ',').replace(',', '.')]💰"
                            jump ponegocjacjach

                    if negocjacje_cena <= 100000 and negocjacje_limit == 0:
                        $ negocjacje_limit = 1
                        zyd "~Łuszczu, udało ci się!~"
                        zyd "~Zszedłeś poniżej 100 tysięcy!~"
                        zyd "~Wiesz co!? Jak uda ci się jeszcze trochę obniżyć cenę to za każde 5 tysięcy poniżej 100 tysięcy dam Ci portfel!~"
                        zyd "~Dobry deal co nie!?~"

                    menu:
                        "{b}Zacznij opowiadać o złotych czasach handlu.(-7.000💰) - 80%%{/b}":
                            luszcz "Pamiętasz, Grzegorz, jak kiedyś wyglądał handel?"
                            luszcz "Człowiek człowiekowi ufał, a interesy robiło się na uścisk dłoni!"
                            luszcz "Gdzie się podziały tamte czasy?"

                            $ kostka = renpy.random.randint(1, 100)

                            if kostka <= 80:
                                $ negocjacje_cena -= 7000

                                grzes "Ehhh, może faktycznie kiedyś było inaczej..."
                                grzes "Dobra, niech będzie [format(negocjacje_cena, ',').replace(',', '.')]💰"

                            else:
                                if negocjacje_grzes == 1:
                                    $ negocjacje_grzes -= 1
                                    show grzesiu zly3

                                    grzes "Huj mnie obchodzą “tamte czasy”"

                                    jump wkurwionygrzes

                                else:
                                    grzes "Tak, tak, a kiedyś to nawet dinozaury chodziły po ulicach."
                                    grzes "Wracajmy do interesów."

                                    luszcz "..."
                                    
                                    if negocjacje_grzes == 3:
                                        show grzesiu zly1
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ lekko się poddenerwował*{/i}"
                                    
                                    else:
                                        show grzesiu zly2
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ mocno się zdenerwował*{/i}"

                        "{b}Wytknij mu błędy w wycenie.(-20.000💰) - 35%%{/b}":
                            luszcz "Emmmm akszuli mój dziadek jest sprzedawcą broni"
                            luszcz "I on mi mówił, że ta broń wcale nie kosztuje, aż tak dużo!"

                            $ kostka = renpy.random.randint(1, 100)

                            if kostka <= 35:
                                $ negocjacje_cena -= 20000

                                grzes "Ehhh, może faktycznie za bardzo ją podniosłem..."
                                grzes "Dobra, niech będzie [format(negocjacje_cena, ',').replace(',', '.')]💰"

                            else:
                                if negocjacje_grzes == 1:
                                    $ negocjacje_grzes -= 1
                                    show grzesiu zly3

                                    grzes "Gówno, a nie dziadek jest ekspertem!"

                                    jump wkurwionygrzes

                                else:
                                    grzes "Jeden rabin powie tak, drugi rabin powie nie"
                                    grzes "Wracajmy do interesów."

                                    luszcz "..."
                                    
                                    if negocjacje_grzes == 3:
                                        show grzesiu zly1
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ lekko się poddenerwował*{/i}"
                                    
                                    else:
                                        show grzesiu zly2
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ mocno się zdenerwował*{/i}"

                        "{b}Powołaj się na prawa konsumenta.(-30.000💰) - 18%%{/b}":
                            luszcz "Chwileczkę! A co z prawami konsumenta!?"
                            luszcz "Mam prawo do uczciwej ceny!"
                            luszcz "Nie możesz sobie tak po prostu zmieniać warunków umowy!"

                            grzes "I co niby z tym zrobisz?"

                            luszcz "Pójdę do UOKiKU!"

                            $ kostka = renpy.random.randint(1, 100)

                            if kostka <= 18:
                                $ negocjacje_cena -= 30000

                                grzes "..."
                                grzes "Wiem, że raczej tego nie zrobisz, ale zabezpieczyć zawsze się warto..."
                                grzes "[format(negocjacje_cena, ',').replace(',', '.')]💰, co na to powiesz?"

                            else:
                                if negocjacje_grzes == 1:
                                    $ negocjacje_grzes -= 1
                                    show grzesiu zly3

                                    grzes "Gówno, a nie UOKiKU!"

                                    jump wkurwionygrzes

                                else:
                                    grzes "Yhy, yhy, że sprzedawca broni cię oszukał?"
                                    grzes "Nie rozśmiejszaj mnie"

                                    luszcz "..."
                                    
                                    if negocjacje_grzes == 3:
                                        show grzesiu zly1
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ lekko się poddenerwował*{/i}"
                                    
                                    else:
                                        show grzesiu zly2
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ mocno się zdenerwował*{/i}"

                        "{b}Zaoferuj jabola za zniżkę.(-10.000💰) - 100%%{/b}" if jabole > 0:
                            luszsz "Ohhh Grzesiu, Grzesiu, a może tak dorzucę ci jakiegoś jabolka i obniżymy lekko cenę?"

                            grzes "Jak mógłbym odmówić za jabolka!"

                            $ jabole -= 1

                            if jabole == 0:
                                $ ile_item += 1

                            grzes "[format(negocjacje_cena, ',').replace(',', '.')]💰, na zdrowię!"

                        "{b}Zaakceptuj ofertę.([format(negocjacje_cena, ',').replace(',', '.')]💰){/b}":
                            grzes "Nooo, to ustalona kwota to [format(negocjacje_cena, ',').replace(',', '.')]💰"
                            jump ponegocjacjach

                    if negocjacje_cena <= 100000 and negocjacje_limit == 0:
                        $ negocjacje_limit = 1
                        zyd "~Łuszczu, udało ci się!~"
                        zyd "~Zszedłeś poniżej 100 tysięcy!~"
                        zyd "~Wiesz co!? Jak uda ci się jeszcze trochę obniżyć cenę to za każde 5 tysięcy poniżej 100 tysięcy dam Ci portfel!~"
                        zyd "~Dobry deal co nie!?~"
                
                    menu:        
                        "{b}Powiedz, że to inwestycja w przyszłość.(-7.000💰) - 90%%{/b}":
                            luszcz "Grzegorz, pomyśl o tym dealu jak o inwestycji w przyszłość, w markę!"
                            luszcz "Zamierzam dokonać wielkich rzeczy za pomocą tej broni!"
                            luszcz "Więc pomyśl sobie jaką renomę zyska twój towar jak to się wydarzy!"

                            $ kostka = renpy.random.randint(1, 100)

                            if kostka <= 90:
                                $ negocjacje_cena -= 7000

                                grzes "..."
                                grzes "W sumie jak o tym myślę to masz dużo racji..."
                                grzes "Dobra, wiesz co?"
                                grzes "[format(negocjacje_cena, ',').replace(',', '.')]💰, za przyszłość!"

                            else:
                                if negocjacje_grzes == 1:
                                    $ negocjacje_grzes -= 1
                                    show grzesiu zly3

                                    grzes "Gówno, a nie renomę!"

                                    jump wkurwionygrzes

                                else:
                                    grzes "Jak ci się uda"
                                    grzes "a w to powątpiewam"

                                    luszcz "..."
                                    
                                    if negocjacje_grzes == 3:
                                        show grzesiu zly1
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ lekko się poddenerwował*{/i}"
                                    
                                    else:
                                        show grzesiu zly2
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ mocno się zdenerwował*{/i}"
                        
                        "{b}Powołaj się na trudną sytuację gospodarczą.(-14.000💰) - 75%%{/b}":
                            luszcz "Grzegorz, czy ty w ogóle obserwujesz sytuację gospodarczą?"
                            luszcz "Inflacja, kryzys, rosnące ceny..."
                            luszcz "Ty wiesz ile ostatnio zapłaciłem za 2 Jabole!?"
                            luszcz "Cały 1 Portfel!!! Ty to rozumiesz!?"

                            $ kostka = renpy.random.randint(1, 100)

                            if kostka <= 50:
                                $ negocjacje_cena -= 14000

                                grzes "no wiem, że są trudne czasy"
                                grzes "..."
                                grzes "Dobra, niech będzie, zlituję się lekko nad tobą"
                                grzes "[format(negocjacje_cena, ',').replace(',', '.')]💰"

                            else:
                                if negocjacje_grzes == 1:
                                    $ negocjacje_grzes -= 1
                                    show grzesiu zly3

                                    grzes "Gówno, a nie inflacja!"

                                    jump wkurwionygrzes

                                else:
                                    grzes "Taaa? No i fajnie"

                                    luszcz "..."

                                    grzes "..."
                                    
                                    if negocjacje_grzes == 3:
                                        show grzesiu zly1
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ lekko się poddenerwował*{/i}"
                                    
                                    else:
                                        show grzesiu zly2
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ mocno się zdenerwował*{/i}"
                        
                        "{b}Zapytaj o zniżkę studencką.(-22.000💰) - 50%%{/b}":
                            luszcz "A czy przysługuje mi jakaś zniżka studencka?"
                            luszcz "No wiesz, trudne życie studenta i tego typu shit"

                            $ kostka = renpy.random.randint(1, 100)

                            if kostka <= 50:
                                $ negocjacje_cena -= 22000

                                grzes "ehhh, też niby byłem kiedyś studentem"
                                grzes "..."
                                grzes "Dobra, niech będzie, dostaniesz tą zniżkę"
                                grzes "[format(negocjacje_cena, ',').replace(',', '.')]💰, dla studenciaka"

                            else:
                                if negocjacje_grzes == 1:
                                    $ negocjacje_grzes -= 1
                                    show grzesiu zly3

                                    grzes "Gówno, a nie zniżka!"

                                    jump wkurwionygrzes

                                else:
                                    grzes "Po co biednemu studentowi 50 tysięcy sztuk karabinów w takim razie?"

                                    luszcz "Eeee, y eeee"

                                    grzes "..."
                                    
                                    if negocjacje_grzes == 3:
                                        show grzesiu zly1
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ lekko się poddenerwował*{/i}"
                                    
                                    else:
                                        show grzesiu zly2
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ mocno się zdenerwował*{/i}"
                        
                        "{b}Powołaj się na ailbib.(-???💰) - ??%%{/b}" if ailbib == 1:
                            luszcz "„Chuj wam wszystkim w dupe”"
                            luszcz "Upsss, em przepraszam, nie chciałem tego powiedzieć"

                            if negocjacje_grzes == 1:
                                $ negocjacje_grzes -= 1
                                show grzesiu zly3

                                grzes "To jest chańba!"

                                jump wkurwionygrzes

                            else:
                                grzes "..."

                                luszcz "..."

                                grzes "..!"
                                
                                if negocjacje_grzes == 3:
                                    show grzesiu zly1
                                    $ negocjacje_grzes -= 1

                                    "{i}*Grześ lekko się poddenerwował*{/i}"
                                
                                else:
                                    show grzesiu zly2
                                    $ negocjacje_grzes -= 1

                                    "{i}*Grześ mocno się zdenerwował*{/i}"
                        
                        "{b}Zaakceptuj ofertę.([format(negocjacje_cena, ',').replace(',', '.')]💰){/b}":
                            grzes "Nooo, to ustalona kwota to [format(negocjacje_cena, ',').replace(',', '.')]💰"
                            jump ponegocjacjach

                    if negocjacje_cena <= 100000 and negocjacje_limit == 0:
                        $ negocjacje_limit = 1
                        zyd "~Łuszczu, udało ci się!~"
                        zyd "~Zszedłeś poniżej 100 tysięcy!~"
                        zyd "~Wiesz co!? Jak uda ci się jeszcze trochę obniżyć cenę to za każde 5 tysięcy poniżej 100 tysięcy dam Ci portfel!~"
                        zyd "~Dobry deal co nie!?~"
                    
                    if negocjacje_cena <= 60000:
                        grzes "Dobra, koniec tego targowania. Albo bierzesz, albo szukaj sobie kogoś innego!"
                        grzes "Ustalona kwota to [format(negocjacje_cena, ',').replace(',', '.')]💰!"
                        jump ponegocjacjach

                    menu:        
                        "{b}Odwróć jego uwagę rozmową.(-10.000💰) - 75%%{/b}":
                            luszcz "A tak w ogóle, Grzegorz, co tam u ciebie?"
                            luszcz "Dawno się nie widzieliśmy. Jak rodzina? Jak interesy?"
                            luszcz "Widziałem ostatnio, że w Krakowie otworzyli nową restaurację..."

                            $ kostka = renpy.random.randint(1, 100)

                            if kostka <= 75:
                                $ negocjacje_cena -= 10000

                                grzes "..."
                                grzes "Dobra, dobra, miło się gada, ale wracając do tematu..."
                                grzes "Niech będzie [format(negocjacje_cena, ',').replace(',', '.')]💰"

                            else:
                                if negocjacje_grzes == 1:
                                    $ negocjacje_grzes -= 1
                                    show grzesiu zly3

                                    grzes "Gówno, a nie resteurację!"

                                    jump wkurwionygrzes

                                else:
                                    grzes "Możesz przestać gadać?"
                                    grzes "Przyszliśmy tu robić interesy, a nie słuchać twojej paplaniny!"

                                    luszcz "..."
                                    
                                    if negocjacje_grzes == 3:
                                        show grzesiu zly1
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ lekko się poddenerwował*{/i}"
                                    
                                    else:
                                        show grzesiu zly2
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ mocno się zdenerwował*{/i}"

                        "{b}Powiedz, że jesteś stundentem ekonomii.(-18.000💰) - 50%%{/b}":
                            luszcz "Grzegorz, jako student ekonomii z 20 letnim doświadczeniem, muszę ci coś powiedzieć."
                            luszcz "Twoja obecna wycena jest kompletnie oderwana od zasad wolnego rynku!"
                            luszcz "Przy takiej marży popyt na twój towar drastycznie spadnie!"
                            luszcz "A chyba nie chcesz stracić potencjalnego klienta?"

                            $ kostka = renpy.random.randint(1, 100)

                            if kostka <= 50:
                                $ negocjacje_cena -= 18000

                                grzes "No proszę, mamy tu prawdziwego ekonomistę."
                                grzes "Dobra, niech ci będzie. [format(negocjacje_cena, ',').replace(',', '.')]💰"

                            else:
                                if negocjacje_grzes == 1:
                                    $ negocjacje_grzes -= 1
                                    show grzesiu zly3

                                    grzes "Gówno, a nie student ekonomii!"

                                    jump wkurwionygrzes

                                else:
                                    grzes "Hmm, widzisz, sprawa jest nieco bardziej skomplikowana."
                                    grzes "Musisz wziąć pod uwagę elastyczność popytu, koszty alternatywne i obecną sytuację makroekonomiczną."
                                    grzes "Do tego dochodzi jeszcze kwestia optymalizacji marży i równowagi rynkowej."

                                    luszcz "..."
                                    luszcz "(O czym on w ogóle mówi?)"

                                    grzes "Dlatego obawiam się, że obniżenie ceny produktu jest dla mnie całkowicie nieopłacalne."
                                    
                                    if negocjacje_grzes == 3:
                                        show grzesiu zly1
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ lekko się poddenerwował*{/i}"
                                    
                                    else:
                                        show grzesiu zly2
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ mocno się zdenerwował*{/i}"
                        
                        "{b}Zachowaj minutę ciszy na cześć tej absurdalnej ceny.(-40.000💰) - 10%%{/b}":
                            luszcz "..."
                            luszcz "..."
                            luszcz "..."
                            luszcz "..."
                            luszcz "..."

                            grzes "..?"
                            grzes "co ty robisz?"

                            luszcz "..."
                            luszcz "..."
                            luszcz "..."
                            luszcz "..."
                            luszcz "..."

                            $ kostka = renpy.random.randint(1, 100)

                            if kostka <= 10:
                                $ negocjacje_cena -= 40000

                                grzes "Dobra, dobra już!"
                                grzes "[format(negocjacje_cena, ',').replace(',', '.')]💰, za tyle ci sprzedam dobrze!?"

                            else:
                                if negocjacje_grzes == 1:
                                    $ negocjacje_grzes -= 1
                                    show grzesiu zly3

                                    grzes "A huj ci w dupę!"

                                    jump wkurwionygrzes

                                else:
                                    grzes "debil"

                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    luszcz "..."
                                    
                                    if negocjacje_grzes == 3:
                                        show grzesiu zly1
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ lekko się poddenerwował*{/i}"
                                    
                                    else:
                                        show grzesiu zly2
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ mocno się zdenerwował*{/i}"

                        "{b}Zaoferuj kiść bananów na zgodę.(-20.000💰) - 60%%{/b}" if banany > 0:
                            luszcz "Grzegorz, może zamiast się kłócić, po prostu zjemy razem bananka?"
                            luszcz "Mam tutaj naprawdę dorodną okazję!"

                            $ kostka = renpy.random.randint(1, 100)

                            if kostka <= 60:
                                $ negocjacje_cena -= 20000

                                grzes "..."
                                grzes "Wiesz co? Zawsze chciałem z kimś zjeść banana na spółkę."

                                $ banany -= 1

                                if banany == 0:
                                    $ ile_item += 1

                                grzes "Masz tę broń za [format(negocjacje_cena, ',').replace(',', '.')]💰 i opierdolmy razem tą bestię!"

                                $ banany -= 1

                                if banany == 0:
                                    $ ile_item += 1

                                luszcz "Itadakimasu!"

                            else:
                                if negocjacje_grzes == 1:
                                    $ negocjacje_grzes -= 1
                                    show grzesiu zly3

                                    grzes "Gówno, a nie bananek!"

                                    jump wkurwionygrzes

                                else:
                                    grzes "Ty naprawdę chcesz mnie przekupić bananem?"
                                    grzes "Palnij ty się w łeb człowieku!"

                                    luszcz "..."
                                    
                                    if negocjacje_grzes == 3:
                                        show grzesiu zly1
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ lekko się poddenerwował*{/i}"
                                    
                                    else:
                                        show grzesiu zly2
                                        $ negocjacje_grzes -= 1

                                        "{i}*Grześ mocno się zdenerwował*{/i}"
                    
                        "{b}Zaakceptuj ofertę.([format(negocjacje_cena, ',').replace(',', '.')]💰){/b}":
                            grzes "Nooo, to ustalona kwota to [format(negocjacje_cena, ',').replace(',', '.')]💰"
                            jump ponegocjacjach 
                    
                    grzes "Dobra, koniec tego targowania. Albo bierzesz, albo szukaj sobie kogoś innego!"
                    grzes "Ustalona kwota to [format(negocjacje_cena, ',').replace(',', '.')]💰!"

                    label ponegocjacjach:
                        $ timer += 15
                        grzes "Bierzesz czy nie?"
                        luszcz "Biorę, biorę, czemó miał bym nie brać!?"

                        if negocjacje_cena > 100000:
                            zyd "~Sssss, Łuszczu coś ty zrobił!?~"
                            zyd "~Tylę pieniędzy, tylę pieniędzy!~"

                            luszcz "~...~"

                        grzes "No to teraz tylko ustalić szczegóły!"
                        grzes "Dwadzieścia tysięcy zaliczki, płatne od ręki."
                        grzes "Resztę uregulujesz później, przelewem."

                        luszcz "Dwadzieścia tysięcy? W gotówce?"

                        grzes "A jak sobie wyobrażasz zaliczkę?"

                        luszcz "No dobra, dobra. Mam przy sobie."

                        zyd "~Spokój Łuszczu, wszystko zgodnie z planem!~"

                        show luszcz bal zorder 5 at slightright

                        luszcz "Proszę, dwadzieścia tysięcy. Policz sobie."

                        $ money -= 20000

                        show luszcz bal at left

                        grzes "..."
                        grzes "Zgadza się. No, to jesteśmy umówieni."

                        grzes "A teraz podam ci numer konta, na który przelejesz pozostałą kwotę."
                        grzes "Zapamiętaj!"

                        grzes "5"
                        grzes "3"

                        grzes "1"
                        grzes "0"
                        grzes "9"
                        grzes "0"

                        grzes "2"
                        grzes "4"
                        grzes "0"
                        grzes "2"

                        grzes "0"
                        grzes "0"
                        grzes "0"
                        grzes "0"

                        grzes "0"
                        grzes "0"
                        grzes "0"
                        grzes "1"

                        grzes "2"
                        grzes "3"
                        grzes "4"
                        grzes "5"

                        grzes "6"
                        grzes "7"
                        grzes "8"
                        grzes "9"

                        zyd "~Dobra zapisałem!~"

                        grzes "Dobrze. Jak tylko przelew dojdzie, dostaniesz namiary na lokalizację, gdzie znajduje się towar."
                        grzes "Interesy z tobą to czysta przyjemność!"

                        show grzesiu krzeslo2
                        play music "audio/music/nocek.mp3"

                        luszcz "..."

                        if negocjacje_cena > 100000:
                            show zyd neutral right at slightright

                            zyd "Zjebałeś trochę Łuszczu, wiesz o tym!?"

                            luszcz "Eeeee yyy eee"

                            zyd "Ehhh, dlatego nie powinno się pracować z żółtodziobami!"

                            luszcz "..."

                            zyd "No nic, dzięki za pomoc czy coś..."

                            hide zyd 

                            luszcz "..."
                            luszcz "To nie moja wina!"
                            luszcz "..."
                            luszcz "anyway, lepiej już stąd pójdę"

                            jump koniec_btask6
                        
                        else:
                            show zyd neutral right at slightright

                            zyd "Brawo Łuszczu! Byłeś świetny!"

                            if 95000 >= negocjacje_cena > 90000:
                                zyd "Masz tu Portfel premii w nagrodę!"

                                $ money += 1
                                "{i}*1 Portfel został dodany do ekwipunku*{/i}"
                            else:
                                if 90000 >= negocjacje_cena > 85000:
                                    zyd "Masz tu 2 Portfele premii w nagrodę!"

                                    $ money += 2
                                    "{i}*2 Portfele zostały dodane do ekwipunku*{/i}"
                                else:
                                    if 85000 >= negocjacje_cena > 80000:
                                        zyd "Masz tu 3 Portfele premii w nagrodę!"

                                        $ money += 3
                                        "{i}*3 Portfele zostały dodane do ekwipunku*{/i}"
                                    else:
                                        if 80000 >= negocjacje_cena > 75000:
                                            zyd "Masz tu 4 Portfele premii w nagrodę!"

                                            $ money += 4
                                            "{i}*4 Portfele zostały dodane do ekwipunku*{/i}"
                                        else:
                                            if 75000 >= negocjacje_cena > 70000:
                                                zyd "Masz tu 5 Portfeli premii w nagrodę!"

                                                $ money += 5
                                                "{i}*5 Portfeli zostało dodanych do ekwipunku*{/i}"
                                            else:
                                                if 70000 >= negocjacje_cena > 65000:
                                                    zyd "Masz tu 6 Portfeli premii w nagrodę!"

                                                    $ money += 6
                                                    "{i}*6 Portfeli zostało dodanych do ekwipunku*{/i}"
                                                else:
                                                    if 65000 >= negocjacje_cena > 60000:
                                                        zyd "Masz tu 7 Portfeli premii w nagrodę!"

                                                        $ money += 7
                                                        "{i}*7 Portfeli zostało dodanych do ekwipunku*{/i}"
                                                    else:
                                                        if 60000 >= negocjacje_cena > 55000:
                                                            zyd "Masz tu 8 Portfeli premii w nagrodę!"

                                                            $ money += 8
                                                            "{i}*8 Portfeli zostało dodanych do ekwipunku*{/i}"
                                                        else:
                                                            if 55000 >= negocjacje_cena > 50000:
                                                                zyd "Masz tu 9 Portfeli premii w nagrodę!"

                                                                $ money += 9
                                                                "{i}*9 Portfeli zostało dodanych do ekwipunku*{/i}"
                                                            else:
                                                                if 50000 >= negocjacje_cena > 45000:
                                                                    zyd "Masz tu 10 Portfeli premii w nagrodę!"

                                                                    $ money += 10
                                                                    "{i}*10 Portfeli zostało dodanych do ekwipunku*{/i}"
                                                                else:
                                                                    if 45000 >= negocjacje_cena > 40000:
                                                                        zyd "Masz tu 11 Portfeli premii w nagrodę!"

                                                                        $ money += 11
                                                                        "{i}*11 Portfeli zostało dodanych do ekwipunku*{/i}"
                                                                    else:
                                                                        if 40000 >= negocjacje_cena > 35000:
                                                                            zyd "Masz tu 12 Portfeli premii w nagrodę!"

                                                                            $ money += 12
                                                                            "{i}*12 Portfeli zostało dodanych do ekwipunku*{/i}"
                                                                        else:
                                                                            if 35000 >= negocjacje_cena > 30000:
                                                                                zyd "Masz tu 13 Portfeli premii w nagrodę!"

                                                                                $ money += 13
                                                                                "{i}*13 Portfeli zostało dodanych do ekwipunku*{/i}"
                                                                            else:
                                                                                if 30000 >= negocjacje_cena > 25000:
                                                                                    zyd "Masz tu 14 Portfeli premii w nagrodę!"

                                                                                    $ money += 14
                                                                                    "{i}*14 Portfeli zostało dodanych do ekwipunku*{/i}"
                                                                                else:
                                                                                    if 25000 >= negocjacje_cena > 20000:
                                                                                        zyd "Masz tu 15 Portfeli premii w nagrodę!"

                                                                                        $ money += 15
                                                                                        "{i}*15 Portfeli zostało dodanych do ekwipunku*{/i}"

                            zyd "Ohhh, jestem z ciebie taki dumny!"
                            zyd "Mały agent Mosadu nam rośnie..."
                            zyd "No nic, ja muszę iść przekazać do centrali co się wydarzyło"
                            zyd "A ty jesteś już wolny, więc baw się!"

                            hide zyd 

                            luszcz "..."
                            luszcz "Żyd jest ze mnie dumny..."
                            luszcz "anyway, lepiej już stąd pójdę"

                            jump koniec_btask6

                    label wkurwionygrzes:
                        $ timer += 15
                        stop music
                        grzes "Kończymy te negocjcje w tej chwili!"
                        grzes "Przy interesach potrzebny jest szacunek, a ty go mi nie okazujesz!"
                        grzes "Żegnam Pana, powodzenia w szukani taniej broni gdzie indziej!!!"

                        show grzesiu krzeslo2
                        play music "audio/music/nocek.mp3"

                        luszcz "..."

                        show zyd neutral right at slightright

                        zyd "Coś ty odjebał Łuszczu!?"

                        luszcz "Eeeee yyy eee"

                        zyd "To była misja wagi państwowej! I ty ją zjebałeś!"

                        luszcz "..."

                        zyd "Oddawaj zaliczkę w tej chwili!"

                        show zyd neutral right at slightleft

                        $ money -= 20000

                        "{i}*Żyd zabiera Łuszczowi 20.000💰 zaliczki*{/i}"

                        show zyd neutral right at slightright

                        zyd "Zawiodłem się na tobie Łuszczu!"

                        hide zyd 

                        luszcz "..."
                        luszcz "upsi dupsi"
                        luszcz "anyway, lepiej już stąd pójdę"

                        jump koniec_btask6

                    label koniec_btask6:
                        scene bg black with fade
                        scene bg bal7 with fade
                        play music "audio/music/bal.mp3"
                        $ renpy.music.set_volume(0.75, delay=0.3)
                        show luszcz bal at center

                        luszcz "emmm co, by tu teraz..."


    play sound "audio/sfx/powiadomienie.mp3"
    queue sound "audio/sfx/powiadomienie.mp3"
    queue sound "audio/sfx/powiadomienie.mp3"

    $ renpy.pause(4.0)

    $ yusuke_dong = 1

    show im yusuke zorder 15 with moveinbottom

    $ renpy.pause(0.4)

    luszcz "(Yusuke do mnie napisał, czy nie chcę z nim pooglądać ludzi na korytarzu)"
    luszcz "(W sumie jeśli nie będzie nic ciekawszego do roboty to mogę pójść...)"

    hide im yusuke

    $ renpy.pause(0.4)

    label btask7:
        $ btask7 = 1
        stop music
        scene bg black with fade
        scene bg bal7 with fade
        $ timer += 15
        play music "audio/music/bal.mp3"
        $ renpy.music.set_volume(0.75, delay=0.3)
        show luszcz bal at slightleft
        show yusuke neutral right at right

        luszcz "(O widzę go w końcu!)"

        show luszcz bal at center

        luszcz "Hej Yusuke, przyszedłem!"

        yusuke "Ciii, ciszej, bo mi ludzi spłoszysz!"
        yusuke "Stań obok mnie i obserwuj!"

        luszcz "..."

        show luszcz bal right at slightright
        show yusuke neutral right zorder 5 at right

        ""
        ""
        ""
        ""
        ""

        luszcz "Yusuke, bo troche nic się nie dzieje"

        yusuke "Spokojnie mistrzu, zaraz coś się wydarzy"
        yusuke "A narazie, waiting for something to happen."

        ""
        ""
        ""
        ""
        ""

        luszcz "Yusuke, bo..."

        show trump neutral2 at left

        yusuke "Patrz! Donald Trump się pojawił!"
        yusuke "Aaaaaaa, patrzy się na nas!"

        show trump neutral2 at slightleft

        trump "O! A panowie co tutaj robią?"

        yusuke "A, ekhhemmm..."
        yusuke "Obserwujemy gości. To niezwykle interesujące źródło inspiracji."

        trump "Inspiracji? Jest pan jakimś twórcą?"

        yusuke "Można tak powiedzieć. Zajmuję się malarstwem."

        trump "Malarstwem! Wspaniale! Uwielbiam sztukę. Szczególnie tę tworzoną przez super inteligencję!"

        yusuke "Super inteligencję? Cóż, osobiście uważam, że prawdziwa sztuka wymaga ludzkiej duszy."

        trump "Ludzkiej duszy! Tak, tak! Ale SI potrafi robić niesamowite rzeczy. Niesamowite! Najlepsze obrazy, jakie kiedykolwiek widziałem!"

        yusuke "Nie jestem przekonany, czy algorytm jest w stanie zastąpić artystyczną wrażliwość."

        trump "Może powinien pan spróbować! Mam pewien pomysł. Namalujesz portret!"

        yusuke "Portret? Czyj?"

        trump "Mój oczywiście! Kogo innego? Chcę czegoś wielkiego! Czegoś, co przejdzie do historii!"
        trump "Jeśli twój portret dorówna obrazką, które robi mi SI to może przemyślę moją opinię na ich temat."
        trump "Co ty na to?"

        yusuke "Eeee, jasne tak! Namaluję Pana Prezydenta najwspanialej jak potrafię!"

        trump "Świetnie! Doprawdy wspaniale!"
        trump "W takim razie udajmy się w bardziej ustronne miejsce, by tego dokonać!"

        $ timer += 15
        stop music
        scene bg black with fade
        scene bg bal18 with fade
        play music "audio/music/nocek.mp3"

        show trump neutral2 at left
        show yusuke neutral right zorder 7 at slightright
        show luszcz bal right at right

        trump "Tu powinno być dobrze, możesz zaczynać"

        show sztaluga at center

        yusuke "Ekheemm, to jaki dokładnie portret chce Pan Prezydent?"

        trump "Chcę emanować władzą na tym obrazie!"

        yusuke "Emmm, emmm tak tak, tak będzie"
        yusuke "Mistrzu pomocy! Co ja mam dokładnie rysować!?"

        menu:
            "{b}Narysuj Trumpa na tronie{/b}":
                $ trump_papież += 1
                luszcz "Narysuj Trumpa na tronie!"

            "{b}Narysuj jak Trump pewnie idzie przed siebie{/b}":
                $ trump_minecraft += 1
                luszcz "Narysuj jak Trump pewnie idzie przed siebie!"

            "{b}Narysuj Trumpa za biurkię w białym domu{/b}":
                $ trump_lego += 1
                luszcz "Narysuj Trumpa za biurkię w białym domu!"

            "{b}Narysuj Trumpa od, którego bije światłość{/b}":
                $ trump_jezus += 1
                luszcz "Narysuj Trumpa od, którego bije światłość!"

        yusuke "Dobrze mistrzu, tak zrobię!"

        scene bg black with fade
        scene bg bal18 with fade
        
        show trump neutral2 at left
        show yusuke neutral right zorder 7 at slightright
        show luszcz bal right at right
        show sztaluga2 at center

        yusuke "Ekhheem, panie Trump czy coś jeszcze powinno być zawarte na obrazie?"

        trump "Moja popularność! Musisz pokazać, że ludzie mnie uwielbiają!"
        trump "Wszyscy mnie uwielbiają!"

        yusuke "Mistrzu..."

        menu:
            "{b}Narysuj Trumpa otoczonego wyznawcami{/b}":
                $ trump_jezus += 1
                luszcz "Narysuj Trumpa otoczonego wyznawcami!"

            "{b}Nie rysuj plebsu{/b}":
                $ trump_minecraft += 1
                $ trump_papież += 1
                $ trump_lego += 1
                luszcz "Nie rysuj plebsu!"
                luszcz "On tylko odwróci uwagę od Trumpa!"

        yusuke "Dobrze mistrzu, tak zrobię!"

        scene bg black with fade
        scene bg bal18 with fade
        
        show trump neutral2 at left
        show yusuke neutral right zorder 7 at slightright
        show luszcz bal right at right
        show sztaluga3 at center

        yusuke "Ekhheem, a czy coś jeszcze powinnienem uwiecznić na płótnie?"

        trump "Mój wygląd oczywiście!"
        trump "Spraw, aby był niepowtarzalny!"

        yusuke "Mistrzu..."

        menu:
            "{b}Narysuj Trumpa w nieregularnych kształtach{/b}":
                $ trump_jezus += 1
                $ trump_papież += 1
                luszcz "Narysuj Trumpa w nieregularnych kształtach!"
            
            "{b}Narysuj Trumpa w regularnych kształtach{/b}":
                $ trump_minecraft += 1
                $ trump_lego += 1
                luszcz "Narysuj Trumpa w regularnych kształtach!"

        yusuke "Dobrze mistrzu, tak zrobię!"

        scene bg black with fade
        scene bg bal18 with fade
        
        show trump neutral2 at left
        show yusuke neutral right zorder 7 at slightright
        show luszcz bal right at right
        show sztaluga4 at center

        yusuke "Ekhheem, ma pan, Panie Trump jeszcze jakieś życzenie?"

        trump "Oczywiściem, że tak!"
        trump "Chcę, abym na obrazie miał ze sobą coś specjalnego!"

        yusuke "Mistrzu..."

        menu:       
            "{b}Narysuj Trumpa z zawieszeniem broni{/b}":
                $ trump_lego += 1
                luszcz "Narysuj Trumpa z zawieszeniem broni!"
            
            "{b}Narysuj Trumpa z naszyjnikiem{/b}":
                $ trump_papież += 1
                luszcz "Narysuj Trumpa z naszyjnikiem!"

            "{b}Narysuj Trumpa z teczką{/b}":
                $ trump_minecraft += 1
                luszcz "Narysuj Trumpa z teczką!"
            
            "{b}Narysuj Trumpa z narzuconym płaszczem{/b}":
                $ trump_jezus += 1
                luszcz "Narysuj Trumpa z narzuconym płaszczem!"

        yusuke "Dobrze mistrzu, tak zrobię!"

        scene bg black with fade
        scene bg bal18 with fade

        show trump neutral2 at left
        show yusuke neutral right zorder 7 at slightright
        show luszcz bal right at right

        $ timer += 15

        if trump_lego >= trump_papież and trump_lego >= trump_minecraft and trump_lego >= trump_jezus:
            show sztaluga5 at center
        else:
            if trump_papież >= trump_lego and trump_papież >= trump_minecraft and trump_papież >= trump_jezus:
                show sztaluga7 at center
            else:
                if trump_jezus >= trump_papież and trump_jezus >= trump_minecraft and trump_jezus >= trump_lego:
                    show sztaluga9 at center
                else:
                    show sztaluga11 at center

        yusuke "Skończyłem! Oto pański portret!"

        trump "Wspaniale! Nie mogę się doczekać!"
        trump "Mam nadzieję, że będzie równie dobry jak obrazy tworzone przez SI!"

        yusuke "Proszę bardzo, Panie Prezydencie!"

        hide sztaluga5
        hide sztaluga7
        hide sztaluga9
        hide sztaluga11
        if trump_lego >= trump_papież and trump_lego >= trump_minecraft and trump_lego >= trump_jezus:
            show sztaluga6 at center
            trump "CO TO MA BYĆ?!"
            trump "DLACZEGO JESTEM Z LEGO I WYGLĄDAM JAK ŚWINIA?!"
            trump "I czemu trzymam zawieszenie broni z Iranem!?"

            yusuke "Ależ, Panie Prezydencie! To bardzo głęboka alegoria!"

            trump "ALE JA NIE CHCIAŁEM ŻADNEJ ALEGORII!"
            trump "CHCIAŁEM PORTRETU! PORTRETU, KTÓRY POKAŻE MOJĄ WIELKOŚĆ!"

            yusuke "Sztuka nie zawsze musi być wiernym odzwierciedleniem rzeczywistości..."

            trump "NIE INTERESUJE MNIE PAŃSKA SZTUKA!"
            trump "SI zrobiłaby to znacznie lepiej!"
            trump "Żegnam panów ozięble!!!"

            hide trump 
            luszcz "..."

            show yusuke neutral

            yusuke "Mistrzu, bo chyba mój obraz nie spodobał się Panu Trumpowi..."

            luszcz "Nie przejmuj się Yusuke, nie każdy jest wstanie docenić prawdziwe arcydzieła"
            luszcz "Jestem pewien, że wiele ludzi nawet na tym balu jest w stanie wydać fortunę za to dzieło!"

            yusuke "..."
            yusuke "Wiesz co? Chyba masz rację!"
            yusuke "Idę poszukać kogoś kto doceni i kupi ten obraz!"
            yusuke "Dziękuję za wszystko mistrzu!"

            hide yusuke 

            luszcz "..."
            luszcz "chyba ja też powinienem już stąd pójść..."

        else:
            if trump_papież >= trump_lego and trump_papież >= trump_minecraft and trump_papież >= trump_jezus:
                show sztaluga8 at center
                trump "Ohhh, jak wspaniały, jak majestatyczny!"
                trump "Wyglądam jak prawdziwy papież!"
                trump "Bardzo mi się podoba, to naprawdę, naprawdę ładny obraz!"

                yusuke "Cieszę się, że się Panu spodobał, Panie Trump!"

                trump "Wiecie co chłopaki?"
                trump "Z racji, że jestem papieżem dam wam po wodzie święconej!"
                trump "Znajcie moją litość!"

                if woda == 0:
                    $ ile_item += 1
                $ woda += 1
                "{i}*Tutorialowa Woda Święcona x 1 została dodana do ekwipunku*{/i}"

                trump "Tak trzymaj niebieski to może kiedyś, cię zatrudnię za miskę ryżu!"

                yusuke "Tak jest, panie prezydencie!"

                trump "Żegnam państwa! Niech Bóg błogosławi Amerykę!"

                hide trump 
                hide sztaluga8 
                show yusuke neutral right at center

                luszcz "..."

                show yusuke neutral at center
                
                yusuke "Zrobiłem to mistrzu! Zrobiłem to!!!"
                yusuke "Namalowałem portret dla samego Trumpa!"

                luszcz "Brawo Yusuke, brawo"
                luszcz "Lecz pamiętaj, że przed tobą nadal długa droga!"
                luszcz "Musisz się jeszcze wiele nauczyć!"

                yusuke "Tak wiem mistrzu"
                yusuke "Dziękuję za wszystko!"

                hide yusuke 

                luszcz "..."
                luszcz "chyba ja też powinienem już stąd pójść..."

            else:
                if trump_jezus >= trump_papież and trump_jezus >= trump_minecraft and trump_jezus >= trump_lego:
                    show sztaluga10 at center

                    trump "OHOHO! CZY TO JA?!"
                    trump "WYGLĄDAM JAK PRAWDZIWY DOKTOR!"
                    trump "DOKTOR WHO? DOKTOR DONALD TRUMP!"
                    trump "NAJLEPSZY DOKTOR NA ŚWIECIE!"

                    luszcz "Emmmm, to chyba nie jest dokto..."

                    trump "Wiecie co? Skoro jestem doktorem to muszę się jak taki zachowywać!"
                    trump "Proszę, trzymajcie piguły na przeczyszczenie!"

                    if pills == 0:
                        $ ile_item += 1
                    $ pills = 10
                    "{i}*10 Pigułek zostało dodanych do ekwipunku*{/i}"

                    trump "Tak trzymaj niebieski to może kiedyś, cię zatrudnię za miskę ryżu!"

                    yusuke "Tak jest, panie prezydencie!"

                    trump "Nooo, to w takim razie żegnam państwa! Niech Bóg błogosławi Amerykę!"

                    hide trump 
                    hide sztaluga10
                    show yusuke neutral right at center

                    luszcz "..."

                    show yusuke neutral at center
                    
                    yusuke "Zrobiłem to mistrzu! Zrobiłem to!!!"
                    yusuke "Namalowałem portret dla samego Trumpa!"

                    luszcz "Brawo Yusuke, brawo"
                    luszcz "Lecz pamiętaj, że przed tobą nadal długa droga!"
                    luszcz "Musisz się jeszcze wiele nauczyć!"

                    yusuke "Tak wiem mistrzu"
                    yusuke "Dziękuję za wszystko!"

                    hide yusuke 

                    luszcz "..."
                    luszcz "chyba ja też powinienem już stąd pójść..."

                else:
                    show sztaluga12 at center
                    trump "Emmm, czemu jestem taki kwadratowy na tym obrazie?"

                    yusuke "Bo jest pan wzorowany na postać z takiej znanej młodzieżowej gierki o nazwie Minecraft"

                    trump "Aaaa, tak tak wiedziałem, wiedziałem"
                    trump "Bardzo ładny, bardzo mi się podoba!"
                    trump "Emmm, a przypomnicie mi co się robi w tej grze?"

                    luszcz "Nooo idzie się do kopalni i kopie się surowce i potem kopie się lepsze surowce jak np diamenty i potem można z nich zrobić różne rzeczy np. diamentowe zbrojki i no..."

                    trump "Diamentowe zbrojki! No przecież kocham diamentowe zbrojki!"
                    trump "Każdy kocha diamentowe zbrojki, co nie chłopaki?"

                    luszcz "Eeee tak panie prezydencie"

                    trump "Hmmm, to wiecie co? Dam wam po jednej skoro wy równiesz je kochacie!"

                    $ klata_liczba += 1
                    if luszcz_klata == 0 and urban_klata == 0 and zyd_klata == 0 and kazuma_klata == 0 and tarczownik_klata == 0 and eminem_klata == 0:
                        $ luszcz_klata = 1
                        $ urban_klata = 1
                        $ zyd_klata = 1
                        $ kazuma_klata = 1
                        $ tarczownik_klata = 1
                        $ eminem_klata = 1
                    $ itemlvl += 3
                    "{i}*Diamentowa Klata x 1 została dodana do ekwipunku*{/i}"

                    trump "Tak trzymaj niebieski i rysuj więcej rysunków tego typu to może kiedyś, cię zatrudnię za miskę ryżu!"

                    yusuke "Tak jest, panie prezydencie!"

                    trump "To ja już was pożegnam w takim razie. Niech Bóg błogosławi Amerykę!"

                    hide trump 
                    hide sztaluga12
                    show yusuke neutral right at center

                    luszcz "..."

                    show yusuke neutral at center
                    
                    yusuke "Zrobiłem to mistrzu! Zrobiłem to!!!"
                    yusuke "Namalowałem portret dla samego Trumpa!"

                    luszcz "Brawo Yusuke, brawo"
                    luszcz "Lecz pamiętaj, że przed tobą nadal długa droga!"
                    luszcz "Musisz się jeszcze wiele nauczyć!"

                    yusuke "Tak wiem mistrzu"
                    yusuke "Dziękuję za wszystko!"

                    hide yusuke 

                    luszcz "..."
                    luszcz "chyba ja też powinienem już stąd pójść..."
        
        scene bg black with fade
        scene bg bal7 with fade
        play music "audio/music/bal.mp3"
        $ renpy.music.set_volume(0.75, delay=0.3)
        show luszcz bal at center

        luszcz "emmm co, by tu teraz..."
    



    play sound "audio/sfx/powiadomienie.mp3"
    queue sound "audio/sfx/powiadomienie.mp3"
    queue sound "audio/sfx/powiadomienie.mp3"

    $ renpy.pause(4.0)

    show im yusuke zorder 15 with moveinbottom

    $ renpy.pause(0.4)

    if yusuke_dong == 1:
        luszcz "(Yusuke znowu do mnie napisał, czy nie chcę z nim pooglądać ludzi na korytarzu)"
        luszcz "(W sumie jeśli nie będzie nic ciekawszego do roboty to mogę pójść...)"
    else:
        luszcz "(Yusuke do mnie napisał, czy nie chcę z nim pooglądać ludzi na korytarzu)"
        luszcz "(W sumie jeśli nie będzie nic ciekawszego do roboty to mogę pójść...)"

    hide im yusuke

    $ renpy.pause(0.4)

    label btask8:
        $ btask8 = 1
        stop music
        scene bg black with fade
        scene bg bal7 with fade
        $ timer += 15
        play music "audio/music/bal.mp3"
        $ renpy.music.set_volume(0.75, delay=0.3)
        show luszcz bal at slightleft
        show yusuke neutral right at right

        if btask7 == 1:
            luszcz "(Jest w tym samym miejscu co ostatnio...)"

            show luszcz bal right at slightright
            show yusuke neutral right zorder 5 at right

            ""
            ""
            ""
            ""
            ""
            ""
            ""
            ""
            ""
            ""
            ""

        else:
            luszcz "(O widzę go w końcu!)"

            show luszcz bal at center

            luszcz "Hej Yusuke, przyszedłem!"

            yusuke "Ciii, ciszej, bo mi ludzi spłoszysz!"
            yusuke "Stań obok mnie i obserwuj!"

            luszcz "..."

            show luszcz bal right at slightright
            show yusuke neutral right zorder 5 at right

            ""
            ""
            ""
            ""
            ""

            luszcz "Yusuke, bo troche nic się nie dzieje"

            yusuke "Spokojnie mistrzu, zaraz coś się wydarzy"
            yusuke "A narazie, waiting for something to happen."

            ""
            ""
            ""
            ""
            ""

            luszcz "Yusuke, bo..."

        show akane neutral at left

        yusuke "Patrz! Kobieta się pojawił!"
        yusuke "Aaaaaaa, patrzy się na mnie!"

        show akane neutral at slightleft

        akane "Dobry wieczór, panowie. Czy bal spełnia jak dotąd wasze oczekiwania?"

        yusuke "Eeeee, tak tak jest super, stoimy tu sobie i oglądamy ludzi i jest fajowo"

        akane "Oglądacie ludzi? Czy mogę zapytać czemu to robicie?"

        yusuke "Cóż, proszę pani, szukam inspiracji do moich dzieł!"

        akane "Rozumiem. Czyli jest pan artystą?"

        yusuke "Otóź to, droga pani! Jestem malarzem!"

        akane "To niesamowite! Podczas pracy w teatrze spotkałam wielu malarzy i wszyscy byli wspaniałymi i utalentowanymi ludźmi!"

        yusuke "Naprawdę?! To cudownie spotkać kogoś, kto docenia prawdziwą sztukę!"

        akane "Oczywiście! Uważam, że malarstwo i aktorstwo mają ze sobą wiele wspólnego."
        akane "Obie dziedziny pozwalają uchwycić i przekazać ludzkie emocje."

        yusuke "Nie mógłbym się bardziej zgodzić!"
        yusuke "..."
        yusuke "Właściwie... skoro już o tym mowa..."

        yusuke "Pani osobowość i sposób bycia są niezwykle interesujące!"

        akane "Doprawdy? Bardzo mi miło."

        yusuke "Mam pewien pomysł! Czy pozwoliłaby mi pani namalować swój portret?"

        akane "Mój portret? Och, to bardzo miła propozycja!"

        yusuke "Chciałbym uchwycić pani elegancję i ekspresję! Jestem przekonany, że powstałoby z tego coś wyjątkowego!"

        akane "Cóż... skoro tak bardzo panu na tym zależy, mogę chyba znaleźć chwilę. Proszę tylko nie oczekiwać zbyt wiele!"

        yusuke "Wspaniale! To będzie prawdziwe arcydzieło!"
        yusuke "W takim razie proszę za mną! Znajdziemy jakieś spokojniejsze miejsce, gdzie będę mógł rozpocząć pracę"

        stop music
        scene bg black with fade
        scene bg bal18 with fade
        play music "audio/music/nocek.mp3"

        show akane neutral at left
        show yusuke neutral right zorder 7 at slightright
        show luszcz bal right at right

        yusuke "Tu powinno być dobre miejsce!"

        show sztaluga at center

        yusuke "Idealnie! Proszę teraz tylko pozostać możliwie nieruchomo, gdyż każdy ruch może wpłynąć na końcowy efekt"

        akane "Rozumiem. A czy w takim razie mogę chociaż od czasu do czasu coś powiedzieć?"

        yusuke "Ależ oczywiście! Rozmowa w żaden sposób mi nie przeszkadza. Proszę tylko unikać gwałtownych ruchów!"

        akane "W takim razie postaram się nie przeszkadzać."

        yusuke "Doskonale! Zaczynajmy!"

        "..."
        "..."
        "..."

        yusuke "Ohhh, doprawdy wspaniała, wybitna!"

        akane "Muszę przyznać, że z dużą pasją podchodzi pan do swojej pracy."

        yusuke "Dziękuję! Chciałbym kiedyś stworzyć coś, co zostanie zapamiętane na pokolenia."

        akane "Czy od zawsze interesował się pan malarstwem?"

        yusuke "Można tak powiedzieć. Mój były mistrz często malował moją mamę. Kiedy zobaczyłem jej portrety, pomyślałem, że sam chciałbym kiedyś tworzyć takie obrazy."
        yusuke "Choć niestety moja mama umarła jak byłem mały, więc nigdy nie namalowałem jej portretu osobiście..."

        akane "Ojjj, przykro mi to słyszeć..."
        akane "A czy w takim razie ojciec wspierał pana w pracy?"

        yusuke "nie"
        yusuke "nie znam go"
        yusuke "zostawił moją mamę zanim się urodziłem..."

        akane "Ojjj, przykro mi to słyszeć..."
        akane "A czy wie pan cokolwiek o swoim ojcu?"

        yusuke "Niewiele. Z tego, co słyszałem, był dość szanowanym człowiekiem."

        akane "Szanowanym? Rozumiem... A czym się zajmował?"

        yusuke "Tego niestety nie wiem. Podobno wyjechał z kraju w poszukiwaniu pracy."

        akane "Wyjechał z kraju...?"

        yusuke "Tak. Przynajmniej tak mi kiedyś powiedziano."

        akane "A czy wie pan, jak wyglądał?"

        yusuke "Cóż, nie mam żadnego zdjęcia, ale mama wspominała, że zawsze ubierał się bardzo elegancko."

        akane "Elegancko, powiada pan..."

        yusuke "Podobno miał też dość orientalną urodę. Nigdy nie dowiedziałem się, co dokładnie miała na myśli."

        akane "Orientalną urodę..."
        akane "..."
        
        luszcz "Yusuke, z tego co mówisz to ja chyba wiem, kto jest twoim ojcem..."

        show yusuke neutral zorder 7 at slightright
        with vpunch

        yusuke "Naprawdę mistrzu!?"

        luszcz "Eeee, z tego co mi się wydaje jest nim..."

        menu:
            "{b}Jan Paweł II{/b}":
                luszcz "...Jan Paweł II"

                with vpunch
                yusuke "Mój tata to... Jan Paweł II?"
                
                hide yusuke 
                akane "..."

                akane "To nie jest prawda"
                akane "Jego ojcem jest Turek"

                luszcz "Ojć upsi, myślałem, że zgadłem dobrze..."
                luszcz "Pójdę to chyba spróbować odkręcić czy coś"

                stop music
                scene bg black with fade
                scene bg bal2 with fade
                $ timer += 15
                play music "audio/music/barka.mp3"
                $ renpy.music.set_volume(0.5, delay=0.3)

                show yusuke neutral right at center
                show luszcz bal right at right
                show papaj right at left

                luszcz "Yusuke! Bo Jan Paweł II nie jest tak naprawdę twoim..."

                yusuke "Ojcze! Tak bardzo tęskniłem..!"
                yusuke "Tyle lat byłem sam po śmierci mamy..."
                yusuke "ja... ja...!"

                papaj "Już nie płacz synu, już jest dobrze!"

                yusuke "Ohhh, ojczę!!!"

                show yusuke neutral right zorder 6 at slightleft

                luszcz "..."
                luszcz "(Emmm, chyba nie chcę mi się jednak tego odkręcać...)"
                luszcz "(Skoro dwie strony są zadowolone to gdzie problem?)"
                luszcz "(...)"

                show luszcz bal at right

                luszcz "(zostawię ich samych)"

            "{b}Donald Trump{/b}":
                luszcz "...Donald Trump"
                
                with vpunch
                yusuke "Mój tata to... Donald Trump?"

                hide yusuke 
                akane "..."

                akane "To nie jest prawda"
                akane "Jego ojcem jest Turek"

                luszcz "Ojć upsi, myślałem, że zgadłem dobrze..."
                luszcz "Pójdę to chyba spróbować odkręcić czy coś"

                stop music
                scene bg black with fade
                scene bg bal6 with fade
                $ timer += 15
                play music "audio/music/sonata11.mp3"
                $ renpy.music.set_volume(1.0, delay=0.3)

                show yusuke neutral right at center
                show luszcz bal right at right
                show trump neutral2 at left

                luszcz "Yusuke! Bo Donald Trump nie jest tak naprawdę twoim..."

                yusuke "Ojcze! Tak bardzo tęskniłem..!"
                yusuke "Tyle lat byłem sam po śmierci mamy..."
                yusuke "ja... ja...!"
                
                trump "WHAT THE SIGMA!?"
                trump "Kim jest ten plebejusz!?"
                trump "Wyprowadźcie go stąd, ale migiem!"

                yusuke "Ojcze, nie poznajesz mnie!?"
                yusuke "To ja, twój syn, Yusuke!"

                if btask7 == 1:
                    yusuke "Namalowałem twój portret wcześniej!"

                trump "Nie mam pojęcia kim jesteś człowieku!"
                trump "Wynoś się stąd, albo ochrona cię wyrzuci!"

                luszcz "Yusuke, bo Trump nie jest tak naprawdę twoim..."

                yusuke "UUUUUUUAAAAAAAGHHHH!!!"

                hide yusuke

                luszcz "...ojcem"
                luszcz "..."
                luszcz "(Ehhh, nie mam już siły za nim ganiać)"
                luszcz "(W domu mu wszystko wyjaśnię)"

                show luszcz bal at right

                luszcz "(A teraz lepiej ulotnię się stąd zanim mnie ochrona wyrzuci)"

            "{b}Turek{/b}":
                luszcz "...Turek"
                
                with vpunch
                yusuke "Mój tata to... Turek?"

                hide yusuke 
                akane "..."

                akane "Jesteś pewien, że powinien znać prawdę?"
                akane "Co jeśli załamie się po spotkaniu z ojcem?"

                luszcz "Yusuke jest moim najsilniejszym uczniem, poradzi sobie"

                akane "jesteś tego pewien?"

                luszcz "..."
                luszcz "Pójdę, pójdę sprawdzić jak przebiegło spotkanie!"

                stop music
                scene bg black with fade
                scene bg bal9 with fade
                $ timer += 15
                play music "audio/music/bal.mp3"
                $ renpy.music.set_volume(0.25, delay=0.3)

                show yusuke neutral right at center
                show luszcz bal right at right
                show turek neutral right at left

                ""
            
                yusuke "Ojcze! Tak bardzo tęskniłem..!"
                yusuke "Tyle lat byłem sam po śmierci mamy..."
                yusuke "ja... ja...!"

                turek "Ohhh synu, to naprawdę ty?"
                turek "Tyle lat cię szukałem!"
                turek "Gdy dowiedziałem się o śmierci mamy od razu wróciłem do Turcji, by cię zabrać ze mną do Polski!"
                turek "Lecz przybyłem za późno i ktoś cię zabrał przede mną"
                turek "Latami sobie wyrzucał, że może gdybym dopłacił do biznes klasy to bym był wcześniej..."
                turek "Płaciłem nawet przeróżnym prywatnym detektywom, by cię odnaleźli, lecz żadnemu się nie udało!"
                turek "..."
                turek "Przepraszam synu, że nie byłem w stanie cię znaleźć wcześniej..."

                yusuke "Ohhh, ojczę!!!"
                
                show yusuke neutral right zorder 6 at slightleft

                luszcz "..."
                luszcz "(Skończyło się lepiej niż myślałem...)"

                show luszcz bal at right

                luszcz "(W takim razie zostawię ich samych, by nadrobili stracony czas)"

            "{b}Maciej Musiał{/b}":
                luszcz "...Maciej Musiał"

                with vpunch
                yusuke "Mój tata to... Maciej Musiał?"

                hide yusuke 
                akane "..."

                akane "To nie jest prawda"
                akane "Jego ojcem jest Turek"

                luszcz "Ojć upsi, myślałem, że zgadłem dobrze..."
                luszcz "Pójdę to chyba spróbować odkręcić czy coś"

                stop music
                scene bg black with fade
                scene bg bal8 with fade
                $ timer += 15
                play music "audio/music/chopin.mp3"
                $ renpy.music.set_volume(1.0, delay=0.3)

                show yusuke neutral right at center
                show luszcz bal right at right
                show musial neutral at left

                luszcz "Yusuke! Bo Maciej Musiał nie jest tak naprawdę twoim..."

                yusuke "Ojcze! Tak bardzo tęskniłem..!"
                yusuke "Tyle lat byłem sam po śmierci mamy..."
                yusuke "ja... ja...!"

                musial "Ekheeem, Synu?"
                musial "Tyle czasu cię szukałem, że ty nawet nie uwierzysz!"

                yusuke "Ojcze..!?"

                musial "Choć tu do mnie synu, się przytulić!"

                yusuke "Ojcze!"

                show yusuke neutral right zorder 6 at slightleft

                luszcz "..."
                luszcz "(Emmm, chyba nie chcę mi się jednak tego odkręcać...)"
                luszcz "(Skoro dwie strony są zadowolone to gdzie problem?)"
                luszcz "(...)"

                show luszcz bal at right

                luszcz "(zostawię ich samych)"
        
        scene bg black with fade
        scene bg bal7 with fade
        play music "audio/music/bal.mp3"
        $ renpy.music.set_volume(0.75, delay=0.3)
        show luszcz bal at center

        luszcz "emmm co, by tu teraz..."




