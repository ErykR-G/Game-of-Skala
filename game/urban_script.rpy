default akcja1 = 0

label urban:
    label urban1:
        scene bg przed_dom_kultury
        show luszcz neutral at center

        luszcz "czyli to ten dom kóltury"
        luszcz "dobra tszeba iść, żeby przekonać skaliczan do walki z księdzem natankiem "
        luszcz "mam nadzieje ze bedzie ok"

        scene bg dom_kultury
        play music "audio/music/dom_kultury.mp3"

        show luszcz neutral at left
        show mclowicz neutral at center
        show staruchy at right

        luszcz "dzień dobry, panie robercie"

        mclowicz "a więc to ty jesteś tym eeeeeee buntownikiem"

        luszcz "tak, chciałbym bardzo panu podziękować za udostępnienie sali"

        mclowicz "iiii w gruncie rzeczy to eeee jestem po twojej stronie, eeeee ale jakby co to się nie znamy"
        mclowicz "mam obok restauracje iiiiii eee nie chce się narażać władzy"
        mclowicz "więc ten eeeeee, ja ide zbierać koperek i jakby co to cie nie widziałem dobra?"

        luszcz "zrozumiałem"

        mclowicz "a i masz eeeee około 20 minut zanim powinna się zjawić inkwizycja eeeeee kościelna, także dobrze by było jakbyś zniknął zanim przyjdą"

        luszcz "dziekuje za ostrzeżenie"

        hide mclowicz
        show luszcz at center

        "{i}Łuszcz wchodzi na scene{/i}"

        luszcz "kochani!!!"
        luszcz "nastały ciężkie czasy"
        luszcz "skała została zaatakowana"
        luszcz "niejaki ksionc Natanek zuzurbował skalny tron"
        luszcz "kler zajoł nasze ukochane miasto"
        luszcz "a to jeszcze nie najgorsza informacja"
        luszcz "ten katol chce przyłonczyć skałe do krakowa!!!"
        luszcz "nie możemy na to pozwolić"
        luszcz "jak żyję, przysięgam bronić suwerenności naszego domu"
        luszcz "ale nie dam sobie rady sam"
        luszcz "stworze fundacje suwerenna skala na którą będziecie mogli wpłacać swoje ciężko zarobione pienionszki"
        luszcz "tylko wasze wpłaty mogą uratować skale"
        luszcz "obiecuje że przynajmniej część nie zostanie zdefrałdowana"
        luszcz "dlatego proszę zebyscie z sercem wsłuchali w nastempójonce słowa"
        luszcz "wyklenty powstań, lódó ziemi"
        luszcz "Powstańcie, których drenczy głut."
        luszcz "pamientajcie, morzemy ich powstrzymać, ale musimy się zjednoczyć"
        luszcz ".........."
        luszcz "to jak pomożecie?"

        all "......."
        all "zzzzzz"
        all "......."

        luszcz "chyba dobrze mi poszło"

        "{i}Łuszcz schodzi ze sceny{/i}"

        show luszcz at left

        show czarodziej neutral right at slightright

        czarodziej  "dupa a nie pomożemy"

        luszcz "co?"

        show czarodziej neutral2 right at slightright
        $ renpy.pause(0.1)
        show czarodziej neutral right at slightright

        czarodziej "gówno hahahahaha pieprzyć"

        luszcz "a ten co to za guwniak"

        show czarodziej neutral2 right at slightright
        $ renpy.pause(0.1)
        show czarodziej neutral right at slightright

        czarodziej "jesteś gupi jeśli myślisz, że coś zdziałasz dupa dupa"

        luszcz "a ty co turreta masz?"

        show czarodziej neutral2 right at slightright
        $ renpy.pause(0.1)
        show czarodziej neutral right at slightright

        czarodziej "dupa pieprzyć cie dupa"

        luszcz "to mogę ci pomoc"
        luszcz "tata mówił, że wystarczy pas na dópe, żeby wyleczyć wszystkie horoby"
        luszcz "i faktycznie na mnie działało"

        show czarodziej neutral2 right at slightright
        $ renpy.pause(0.1)
        show czarodziej neutral right at slightright

        czarodziej "odsun się pieprzyć"

        show czarodziej neutral2 right at slightright
        $ renpy.pause(0.1)
        show czarodziej neutral right at slightright

        czarodziej "jestem potenznym czarodziejem dupa dupa"

        show czarodziej neutral2 right at slightright
        $ renpy.pause(0.1)
        show czarodziej neutral right at slightright

        czarodziej "zanim cie zabije chciałbym ci zadac jedno pytanie"  

        show czarodziej neutral2 right at slightright
        $ renpy.pause(0.1)
        show czarodziej neutral right at slightright

        czarodziej "czy chciałbyś może porozmaiać o tym co stało się z magami ognia?"

        luszcz "nie?" 

        show czarodziej neutral2 right at slightright
        $ renpy.pause(0.1)
        show czarodziej neutral right at slightright

        czarodziej "no właśnie a powinieneś dupa pieprzyć"

        luszcz "wiesz jeszcze chyba przyjmują w oknie życia"

        show czarodziej neutral2 right at slightright
        $ renpy.pause(0.1)
        show czarodziej neutral right at slightright

        czarodziej "AAAAA DUPA PIEPRZYĆ"

        show czarodziej neutral2 right at slightright
        $ renpy.pause(0.1)
        show czarodziej neutral right at slightright

        "{i}Czarodziej zaczyna castować jakiś spell{/i}"

        nikt "nie tak szybko"

        show czarodziej neutral2 right at slightright
        $ renpy.pause(0.1)
        show czarodziej neutral right at slightright

        czarodziej "co do dupy"

        show urban neutral right at left
        show luszcz neutral:
            xalign 0.3
            yalign 1.0

        czarodziej "myślałem, że już nie żyjesz"

        urban "prima aprilis skurwysynie"

        urban "sam sobie z nim nie dasz rady"
        urban "może nie wygląda na silnego ale z wielkim autyzmem wiąże się wielka siła"
        urban "jednak w dwójke możemy sobie poradzić"
        urban "wystarzy spuscic mu wpierdol, a pas już mam"
        urban "więc jeśli pozwolisz"

        luszcz "w takim razie zaczynajmy"

        show czarodziej neutral2 right at slightright
        $ renpy.pause(0.1)
        show czarodziej neutral right at slightright

        $ renpy.pause(0.1)

        show czarodziej neutral2 right at slightright
        $ renpy.pause(0.1)
        show czarodziej neutral right at slightright

        czarodziej "dupa dupa"

        $ urban_sojusznik = 1
        $ liczba_sojusznikow += 1
        $ akcja1 = 1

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

        jump fight91

        label after_fight91:
            scene bg dom_kultury
            play music "audio/music/dom_kultury.mp3"
            $ urban_sojusznik = 0
            $ liczba_sojusznikow -= 1
            $ urban_nic = 3
            if urban_klata == 3:
                $ urban_klata = 1
                $ klata_liczba += 1
                $ urban_hp -= 7
            if ring == 3:
                $ ring = 1
            if vr == 3:
                $ vr = 1
            if memy == 3:
                $ memy = 1
            if ziemia == 3:
                $ ziemia = 1
            if zloty == 3:
                $ zloty = 1
            if nogi == 3:
                $ nogi = 1
                $ urban_hp -= 15
            
            if urban_przepychaczka == 3:
                $ urban_min_attack -= 2
                $ urban_max_attack -= 2
                $ urban_przepychaczka = 1
                $ przepychaczka_liczba += 1
                $ fuck = 3
                $ urban_min_attack += 0
                $ urban_max_attack += 2
            
            if stop == 3:
                $ urban_min_attack -= 1
                $ urban_max_attack -= 4
                $ stop = 1
                $ fuck = 3
                $ urban_min_attack += 0
                $ urban_max_attack += 2
            
            if miecz_swietlny == 3:
                $ urban_min_attack -= 3
                $ urban_max_attack -= 2
                $ miecz_swietlny = 1
                $ fuck = 3
                $ urban_min_attack += 0
                $ urban_max_attack += 2
            
            if ostrza_chaosu == 3:
                $ urban_min_attack -= 0
                $ urban_max_attack -= 1
                $ ostrza_chaosu = 1
                $ fuck = 3
                $ urban_min_attack += 0
                $ urban_max_attack += 2
            
            if patyk == 3:
                $ urban_min_attack -= 1
                $ urban_max_attack -= 3
                $ patyk = 1
                $ fuck = 3
                $ urban_min_attack += 0
                $ urban_max_attack += 2
            
            if bazooka == 3:
                $ urban_min_attack -= 1
                $ urban_max_attack -= 1
                $ bazooka = 1
                $ fuck = 3
                $ urban_min_attack += 0
                $ urban_max_attack += 2
            
            if miecz3d == 3:
                $ urban_min_attack -= 2
                $ urban_max_attack -= 3
                $ miecz3d = 1
                $ fuck = 3
                $ urban_min_attack += 0
                $ urban_max_attack += 2

            show luszcz neutral at slightleft
            show urban neutral at slightright

            if fight91_przegranko < 12:
                $ teamlvl = teamlvl + 180 - 10*fight91_przegranko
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
            $ fight91_przegranko = 0
            luszcz "o jacie jacie, ale ma pan wielkie usz.... eeee znaczy dziekuje za pomoc"

            urban "jeszcze mi nie dziękuj, bardzo mnie ruszyła twoja przemowa"
            urban "a poza tym tez nie nawidze tych szalonych katoli"
            urban "nazywam się jerzy i mogę ci pomoc walczyc z natankiem"

            luszcz "witam ja jeste---"

            urban "nie obchodzi mnie kim jesteś"
            urban "ale jestem w stanie zebrać kolegów i cie wspomóc"
            urban "ale nie tutaj o tym, za chwile przybędzie tu inkwizycja"
            urban "przyjdź do bunkra przy jeziorze przy skalnej granicy"

            luszcz "(Poczułem silną nienawiść do katoli od Jerzego Urbana...)"

            play music "audio/music/mope.mp3"
            scene bg interrogation_room with wipeup
            show luszcz prison at slightright
            show bartuch neutral at slightleft
            bartuch "Byłem zdumiony twoimi wpływami w Deep State"
            bartuch "Musiałem miec wsparcie jakiegoś ich przedstawiciela..."
            bartuch "KTO TO BYŁ!?"

            scene bg dom_kultury with Fade(1.0, 0.5, 1.0, color="#fff")
            show luszcz neutral at slightleft
            show urban neutral at slightright

            $ renpy.pause(0.5)

            $ social_links["urban"]["known"] = True
            
            $ renpy.music.set_volume(0.25, delay=0.3)
            show social_credits zorder 15 with dissolve
            play sound "audio/sfx/tarot.mp3"
            $ renpy.pause(14.0)
            hide social_credits with dissolve
            $ renpy.music.set_volume(1.0, delay=0.3)

            play music "audio/music/dom_kultury.mp3"

            stop sound

            luszcz "rodzice mowili żeby nie spotykać się z jakimiś starymi dziadami w podejrzanych miejscach"
            luszcz "takze chyba musze powiedzieć" 
            luszcz "jasne bende" 

            urban "w takim razie widzimy się na miejscu"

            $ urban_wybory = 1
            $ urban_social_link = 1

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
    
    label urban2:
        play music "audio/music/natura.mp3"
        if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
            scene bg bunkier3 with fade
        else:
            scene bg bunkier3_noc with fade
        show luszcz neutral at center
        luszcz "To chyba tutaj"

        scene bg bunkier
        show luszcz neutral at left
        show urban neutral at center
        show jaruzel neutral at slightright
        show girek neutral at right
        play music "audio/music/redsun.mp3"
        urban "o witaj młodzieńcze"
        urban "wiedziałem, że przyjdziesz"
        urban "pozwól, że przedstawie ci moich towarzyszy"
        urban "to jest wojtek"

        jaruzel "czołem"

        urban "a to edward"

        girek "Здравствуйте (zdrastwujtie) eeee znaczy witam"

        luszcz "dzien dobry" 

        urban "to są moi koledzy z PZPR"

        luszcz "w sensie z polskiego związku piłki ręcznej?"

        urban "eee no coś takiego" 
        urban "towarzysze, w skale władze przejął jakiś ksiądz"
        urban "władza centralna obiecała nam autonomie, ale on raczej tego nie uszanuje"

        girek "to wyśle się jakiegoś moherowego agenta z trucizną i po problemie"

        urban "obawiam się, że tym razem to nie zadziała"

        jaruzel "zanim jeszcze zeszliśmy do podziemia to byłaby to opcja"
        jaruzel "ale ostatnio już ledwo nam wyszło nie możemy robie pozwolić"
        jaruzel "a dodatkowo wygląda jakby ten sekciarz miał dobrą ochronę"

        girek "gdyby tylko nie papieżak to byśmy nie musieli siedzieć w tym gównie"

        luszcz "ej ale od papaja to ty się odwal"
        luszcz "ojciec swienty to był przecież największy polak na świecie"
        luszcz "a nawet...."
        luszcz "w polsce"

        jaruzel "a ten to skąd się urwał, że papieża wyznaje?"

        girek "te jerzy skąd ty kto przywlokłeś"
        girek "on mi wygląda na kuca"
        girek "i jeszcze zaraz nam zacznie o sprzedaży paróweczek gadać"

        luszcz "co? o czym on mówi"

        urban "hmmm"
        urban "hmmhmhmmm"
        urban "chyba jesteś gotowy by pozwać prawdę"
        urban "być może słyszałeś, że 3 dekady temu"
        urban "na podstawie obrad kulistego stołu dokonano przemiany ustrojowej"
        urban "to powszechny fakt"
        urban "jednak tylko nieliczny wiedzą o tajnym protokole Urban-Wałęsa"

        luszcz "czyli dlatego jeszcze nie siedzicie, ani w więzieniu, ani Choroszczy?"

        urban "dokładnie, a nawet lepiej" 
        urban "prowadzimy gabinet cienia, który kontroluje obecny rząd"

        luszcz "czyli to wszystko jednak wasza wina, a nie tuska!?"

        urban "nie no wina tuska są bardzo smaczne, mamy spory zapas"
        urban "chcesz trochę?"

        luszcz "bardzo chent---"

        jaruzel "DOŚĆ"
        jaruzel "jak nie załatwimy natanka to ogarną, że podbieramy wina z pobliskich parafii"
        jaruzel "i nie można pić przed pracą"

        girek "nie no, można tylko trzeba wstawać rano, na tym polega odpowiedzialność"
        girek "poza tym w Polsce to nie da się na trzeźwo"

        urban "co prawda to prawda ale nie o tym teraz"
        urban "faktycznie trzeba teraz popracować"
        urban "awięc tak jak mówiłem"
        urban "PRL nigdy nie umarł zmienił tylko forme"

        luszcz "i wałesa się na to po prostu zgodził?"

        urban "nie było łatwo, musiałem zaspokoić jego ego a jak wiadomo jest one po prostu kuuuurwa gigantyczne"
        urban "straciłem tam większość mojej godności, ale było warto"
        urban "dzięki mojemu poswieceniu komuna w Polsce przetrwala"
        urban "i zaczela się nawet przelewac do brukseli"

        luszcz "czyli braun miał racje o eurokołhozie!?"

        urban "nie potwierdzam, nie zaprzeczam"
        urban "ale jakby okazało się ze skończy tak jak Lepper, to na pewno będzie to przypadek"

        luszcz "to są te całe kremlowskie metody?"

        urban "najlepsze techniki FSB, sam putin nam je przekazywał"

        urban "wróćmy do sedna naszej dyskusji"
        urban "powiem ci jaki mamy plan na pokonanie księdza natanka"       
        urban "jednak chciałbym ci przedstawić pewną ofertę"
        urban "przejdźmy do ustronnego pokoju"

        luszcz "chyba nie chcesz mnie teraz zgwałcić?"

        urban "obrzydliwy jesteś, zamknij się bo jeszcze zmienie zdanie"

        scene bg bunkier2
        show urban neutral right at slightleft
        show luszcz neutral right at slightright

        luszcz "dobra to co to za oferta"

        urban "ksiądz natanek to tylko czubek góry lodowej"
        urban "następnie będzie trzeba pokonać masonów, burżuji i inne kapitalistyczne szuje"
        urban "będziemy walczyć dopóki nie osiągniemy rewolucji światowej i obalimy cały zachód"
        urban "jednakże, żeby tego dokonać trzeba pozmieniać stare i zepsute części"
        urban "wyświadcze ci przysługe i ci pomoge, ale najpierw musisz zrobić coś dla mnie"

        luszcz "zamieniam się w słuch"

        urban "jak to stalin mówił, chwilę przed wojną trzeba zrobić czystkę we własnej partii"
        urban "bez urazy ale od chlania przez 30 lat stracili większość sprawności umysłowych"
        urban "a poza tym już mnie świerzbi reka tak dawno nie popelnialem rzadnych zbrodni wojennych"    

        luszcz "co racja to racja, tez tesknie za strzelaniem do bosniakow"
        luszcz "ale skoro poprzebujemy ludzi do walki z natankiem to nie warto zrobić tego, nie wiem innym razem"

        urban "nie no z nimi to było by za latwo wiec trzeba trochę podnieść poziom trudnosci"
        urban "jeszcze skonczylibyscie gre z 10 minut, a tak nie można"

        luszcz "co? jaka gra? jacy wy?"

        urban "....."
        urban "oj wymskło mi się"
        urban "w każdym razie zaraz po czystce trzeba by było obczaić tą [[następna lokacja]"

        luszcz "no ja nie wiem czy się zgadzam na coś takiego"

        urban "no chłopie nie wydziwiaj, zrób to dla fabuły"

        luszcz "eeeeem"

        urban "to jak dołączysz do mnie?"

        menu:
            "{b}nigdy komóhy{/b}":
                luszcz "nigdy komóhy, znacie takie przysłowie? ONRowcy wymyślili [[COŚ], a na drzewie zamiast liści bendom wisieć komónisći"  
                urban "ale czemu?"
                urban "przecież cytowałeś międzynarodówkę na wiecu"

                luszcz "naprawdę? a to missclick"

                urban "myślałem że jesteś mądrzejszy, ale najwyraźniej się myliłem"
                urban "w każdym razie wybrałeś śmierć"

                luszcz "cichaj stary dziadzie, dzwonie na psy i was zamknom w 3 sekundy"

                urban "chłopie przecież połowa policji to jeszcze w zomo służyła, nic ci to nie da"

                luszcz "no cusz, chciałem po dobroci"
                luszcz "teraz bende mósiał was zabić"

                urban "Edward, wojtek!!! chodzcie tu"
                urban "trzeba tu naklepać jednemu libkowi"

                luszcz "simierć wrogom ojczyzny!!!"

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

                jump fight111

            "{b}no dobra{/b}":
                luszcz "no dobra, w sumie wujek to jednak miał rację, pomogę ci"

                urban "zuch chłopak"
                urban "jak nam się uda to nawet dam ci order przodownika pracy"
                urban "dobra to chodz ich nakl-----"

                show jaruzel neutral at slightright
                show girek neutral at right
                show urban neutral right at left
                show luszcz neutral at slightleft

                jaruzel "i ty urbanie przeciwko nam?"
                jaruzel "a stalin mówił, żeby nie ufać żydom"

                urban "chłopaki, to nie tak"

                girek "zamknij się, jesteś elementem wywrotowym"
                girek "moskwa się o tym dowie"

                urban "a wsadz se w dupe ta twoją moskwe"

                jaruzel "a skoncz pierdolić i walcz jak czlowiek" 

                urban "z przyjemnoscią"
                urban "na nich"

                $ urban_sojusznik = 1
                $ liczba_sojusznikow += 1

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

                jump fight111

                label after_fight111:
                    if urban_sojusznik == 1:
                        play music "audio/music/redsun.mp3"
                        scene bg bunkier2
                        show luszcz neutral at slightleft
                        show urban neutral at slightright

                        $ urban_sojusznik = 0
                        $ liczba_sojusznikow -= 1
                        $ urban_nic = 3
                        if urban_klata == 3:
                            $ urban_klata = 1
                            $ klata_liczba += 1
                            $ urban_hp -= 7
                        if ring == 3:
                            $ ring = 1
                        if vr == 3:
                            $ vr = 1
                        if memy == 3:
                            $ memy = 1
                        if ziemia == 3:
                            $ ziemia = 1
                        if zloty == 3:
                            $ zloty = 1
                        if nogi == 3:
                            $ nogi = 1
                            $ urban_hp -= 15
                        
                        if urban_przepychaczka == 3:
                            $ urban_min_attack -= 2
                            $ urban_max_attack -= 2
                            $ urban_przepychaczka = 1
                            $ przepychaczka_liczba += 1
                            $ fuck = 3
                            $ urban_min_attack += 0
                            $ urban_max_attack += 2
                        
                        if stop == 3:
                            $ urban_min_attack -= 1
                            $ urban_max_attack -= 4
                            $ stop = 1
                            $ fuck = 3
                            $ urban_min_attack += 0
                            $ urban_max_attack += 2
                        
                        if miecz_swietlny == 3:
                            $ urban_min_attack -= 3
                            $ urban_max_attack -= 2
                            $ miecz_swietlny = 1
                            $ fuck = 3
                            $ urban_min_attack += 0
                            $ urban_max_attack += 2
                        
                        if ostrza_chaosu == 3:
                            $ urban_min_attack -= 0
                            $ urban_max_attack -= 1
                            $ ostrza_chaosu = 1
                            $ fuck = 3
                            $ urban_min_attack += 0
                            $ urban_max_attack += 2
                        
                        if patyk == 3:
                            $ urban_min_attack -= 1
                            $ urban_max_attack -= 3
                            $ patyk = 1
                            $ fuck = 3
                            $ urban_min_attack += 0
                            $ urban_max_attack += 2
                        
                        if bazooka == 3:
                            $ urban_min_attack -= 1
                            $ urban_max_attack -= 1
                            $ bazooka = 1
                            $ fuck = 3
                            $ urban_min_attack += 0
                            $ urban_max_attack += 2
                        
                        if miecz3d == 3:
                            $ urban_min_attack -= 2
                            $ urban_max_attack -= 3
                            $ miecz3d = 1
                            $ fuck = 3
                            $ urban_min_attack += 0
                            $ urban_max_attack += 2
                        
                        if fight111_przegranko < 12:
                            $ teamlvl = teamlvl + 250 - 15*fight111_przegranko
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
                        $ fight111_przegranko = 0
                        urban "dziekuje ci, dzięki tobie światowa rewolucja będzie mogla rokwitnac na całym swiecie"

                        $ urban_sojusznik = 1
                        $ liczba_sojusznikow += 1

                        urban "wywiązałeś się ze swojej części umowy, jestem teraz to twojej dystozycji"

                        luszcz "(Poczułem niesamowitą więż jaką stworzyłeś z Jerzym Urbanem)"
                        $ social_links["urban"]["rank"] = 2
                        $ social_links["urban"]["description"] = "Oddałby za mnie swe uszy (chyba)."
                        $ social_links["urban"]["show_meeting"] = False
                        $ social_links["urban"]["background_color"] = "#2326cc"
                        show social_credits zorder 15 with dissolve
                        $ renpy.pause(2.5)
                        hide social_credits with dissolve

                        luszcz "w takim razie, za mną"

                        if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                            scene bg bunkier3 with fade
                        else:
                            scene bg bunkier3_noc with fade
                        play music "audio/music/natura.mp3"
                        show luszcz neutral at slightleft
                        show urban neutral at slightright

                        luszcz "nie wiem czego się spodziewałem po tym bunkrze, ale na pewno nie tego"
                        luszcz "w każdym razie czuje, że jestem coraz bliżej obalenia ksieńca natanka "

                        $ urban_wybory = 2
                        $ urban_social_link = 2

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
                        play music "audio/music/redsun.mp3"
                        scene bg bunkier2
                        show luszcz neutral at center
                        $ social_links["urban"]["rank"] = 2
                        $ social_links["urban"]["description"] = "Jak to babcia mówiła ”dobry komóh to martwy komóh”."
                        $ social_links["urban"]["show_meeting"] = False
                        $ social_links["urban"]["background_color"] = "#770808"
                        
                        if fight111_przegranko < 12:
                            $ teamlvl = teamlvl + 250 - 15*fight111_przegranko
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
                        $ fight111_przegranko = 0
                        luszcz "no szkoda, myślałem, że się dogadamy"
                        luszcz "ale babcia jednak miała dobre powiedzenie"
                        luszcz "”dobry komóh to martwy komóh”"

                        if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                            scene bg bunkier3 with fade
                        else:
                            scene bg bunkier3_noc with fade
                        play music "audio/music/natura.mp3"
                        show luszcz neutral at center

                        luszcz "no cusz, nie wiem czego się spodziewałem, ale na pewno nie tego"
                        luszcz "mam wrażenie jakby to była strata czasu, oby nie był to decydujący czynnik"

                        $ urban_wybory = 10
                        $ urban_social_link = 10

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





