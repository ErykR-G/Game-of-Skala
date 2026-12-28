default gacie_ukradniete = 0
default grzegorz = 0

label kazuma:
    label kazuma1:
        scene ss1 with fade
        play music "audio/music/ryby.mp3"
        show luszcz neutral at left
        kazuma "Siema, przyszedłeś połowić?"

        menu:
            "{b}Chcę połowić{/b}":
                luszcz "Chętnie."

                play sound "audio/sfx/start.mp3"

                scene ss2

            "{b}Nie chcę połowić{/b}":
                luszcz "Nie, tak się tylko rozglądam."

                kazuma "Szkoda, wartościowe śmieci można tu wyłowić."

                if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                    play music "audio/music/pole.mp3"
                else:
                    play music "audio/music/pole_noc.mp3"
                jump granica

        "{i}.{/i}"
        "{i}.{/i}"
        "{i}.{/i}"

        kazuma "o!"

        play sound "audio/sfx/powrot.mp3"

        scene ss3

        kazuma "Jackpot!"

        kazuma "Skąd to jezioro ma w ogóle takie rzeczy?"

        play sound "audio/sfx/beta.mp3"
        scene ss4
        luszcz "Dobre pytanie"
        luszcz "Długo tu już siedzisz?"

        play sound "audio/sfx/start.mp3"
        scene ss5

        kazuma "Nie no, jakoś z dwie godzinki."

        luszcz "huh."
        luszcz "To musisz mieć dużo szczęścia"

        kazuma "Yup."

        "{i}.{/i}"
        "{i}.{/i}"
        "{i}.{/i}"

        luszcz "o!"

        play sound "audio/sfx/powrot.mp3"
        scene ss6

        luszcz "Patż, Grzegorz!"
        luszcz "Schowam go do kieszeni."

        play sound "audio/sfx/beta.mp3"
        scene ss7

        kazuma "Fajny,"
        kazuma "fajny pies."

        play sound "audio/sfx/start.mp3"
        scene ss5

        luszcz "W ogóle czemu tu tak hurtowo łowisz?"

        kazuma "Nie wiem czy powinienem o tym mówić na głos"
        kazuma "Skąd mam wiedzieć że nie wygadasz?"

        luszcz "Uszy słyszą oczy widzą usta milczą"
        luszcz "Śmierć konfidentom!"

        kazuma "W takim razie dobra"
        kazuma "Ogółem to po mojej ostatniej przygodzie popadłem w ogromny dług"
        kazuma "Zazwyczaj spłacam długi idąc na kolejne przygody i dorabiając się na nich,"
        kazuma "Ale tym razem nigdzie nie widzę żadnego srogo płacącego questa"
        kazuma "Więc muszę znaleźć nowe sposoby na pieniądze."
        kazuma "Akurat tutaj mają darmowe wędki, więc zacząłem od łowienia."
        kazuma "Potem spróbuję sprzedać cały ten grat i potęgować zysk w kasynie"
        kazuma "O, i nie wiem czy wspomniałem ale ściga mnie urząd skarbowy."

        luszcz "Ciekawe masz rzycie."
        luszcz "Ale serio, nie spodziewałbym się nigdy że morzna tu wyłowić tyle rzeczy. Muszę zacząć tu wracać."

        kazuma "Ostrzegam, że raczej nie wyłowisz ćwiartki tego co ja, ale yeah. Sam się nie spodziewałem takich wyników. Nawet nie wiem jak to przenieść."
        kazuma "A w ogóle to czym ty się w życiu zajmujesz?"

        luszcz "Jestem na misji!"
        luszcz "Ksiądz na ostatniej mszy ogłosił że w najblirzszą niedzielę Skała zostanie pochłonienta przez Kraków."
        luszcz "Drań robi to czysto dla zarobku! Nie ma powodu żeby oddawać im naszą niepodległość!"

        kazuma "Kraków? Tutaj?!"
        kazuma "W Krakowie szukają mnie za moje długi! Dopiero co udało mi się uciec!"
        kazuma "Gdybym mógł to bym ci pomógł w twojej sprawie, ale muszę najpierw postawić się na nogi."

        luszcz "Spoko sam, fakt że jesteś po mojej stronie to durzo."
        luszcz "btw mam na imie Łuszcz, a ty?"

        kazuma "Nazywam się Kazuma."

        trump "Tak, brązowowłosy animochłopiec poszedł w tą stronę."
        trump "Teraz poproszę o tego piątaka."

        kazuma "Chwila… co?"

        scene bg jezioro10
        show kazuma neutral right at left 
        show luszcz neutral at slightleft
        show policja1 neutral at slightright
        show policja2 neutral at right

        ""

        us "Czy jest tu jakiś Kazuma Sato?"

        show kazuma neutral right at slightleft
        show luszcz neutral at left

        kazuma "Tak, jestem Kazuma."
        kazuma "Znaczy!! Um….!!"

        us "Proszę się nie ruszać! Rączki do góry!"

        kazuma "Nie no bez jaj, jak mnie tak szybko znaleźliście?"

        us "Dostaliśmy donosicielski telefon na pana! Jest pan aresztowany!"

        kazuma "Nie wierzę! To ty!?"

        luszcz "Przecież widziałeś że ciągle byłem koło ciebie!"

        kazuma "To weź bądź kolega i mi tu pomóż!"

        luszcz "Dobra dobra"
        luszcz "Z psami zawsze powalcze"

        $ grzegorz = 1

        $ kazuma_sojusznik = 1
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

        jump fight161

    label after_fight161:
        $ kazuma_sojusznik = 0
        $ liczba_sojusznikow -= 1
        $ kazuma_nic = 5
        if kazuma_klata == 5:
            $ kazuma_klata = 1
            $ klata_liczba += 1
            $ kazuma_hp -= 7
        if ring == 5:
            $ ring = 1
        if vr == 5:
            $ vr = 1
        if memy == 5:
            $ memy = 1
        if ziemia == 5:
            $ ziemia = 1
        if zloty == 5:
            $ zloty = 1
        if nogi == 5:
            $ nogi = 1
            $ kazuma_hp -= 15
        
        if kazuma_przepychaczka == 5:
            $ kazuma_min_attack -= 2
            $ kazuma_max_attack -= 2
            $ kazuma_przepychaczka = 1
            $ przepychaczka_liczba += 1
            $ chunchunmaru = 5
            $ kazuma_min_attack += 0
            $ kazuma_max_attack += 6
        
        if stop == 5:
            $ kazuma_min_attack -= 1
            $ kazuma_max_attack -= 4
            $ stop = 1
            $ chunchunmaru = 5
            $ kazuma_min_attack += 0
            $ kazuma_max_attack += 6
        
        if miecz_swietlny == 5:
            $ kazuma_min_attack -= 3
            $ kazuma_max_attack -= 2
            $ miecz_swietlny = 1
            $ chunchunmaru = 5
            $ kazuma_min_attack += 0
            $ kazuma_max_attack += 6
        
        if ostrza_chaosu == 5:
            $ kazuma_min_attack -= 0
            $ kazuma_max_attack -= 1
            $ ostrza_chaosu = 1
            $ chunchunmaru = 5
            $ kazuma_min_attack += 0
            $ kazuma_max_attack += 6
        
        if patyk == 5:
            $ kazuma_min_attack -= 1
            $ kazuma_max_attack -= 3
            $ patyk = 1
            $ chunchunmaru = 5
            $ kazuma_min_attack += 0
            $ kazuma_max_attack += 6
        
        if bazooka == 5:
            $ kazuma_min_attack -= 1
            $ kazuma_max_attack -= 1
            $ bazooka = 1
            $ chunchunmaru = 5
            $ kazuma_min_attack += 0
            $ kazuma_max_attack += 6
        
        if miecz3d == 5:
            $ kazuma_min_attack -= 2
            $ kazuma_max_attack -= 3
            $ miecz3d = 1
            $ chunchunmaru = 5
            $ kazuma_min_attack += 0
            $ kazuma_max_attack += 6

        if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
            scene bg jezioro
        else:
            scene bg jezioro_noc
        play music "audio/music/ryby.mp3"
        show kazuma neutral at slightright
        show luszcz neutral at slightleft

        if fight161_przegranko < 12:
            $ teamlvl = teamlvl + 130 - 10*fight161_przegranko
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
        $ fight161_przegranko = 0
        if gacie_ukradniete > 0:
            luszcz "Czemu kradniesz ludziom ich gacie??"

            kazuma "Działa? Działa."
            kazuma "Po co zbędne pytania."
            kazuma "Zresztą, nie ludziom. Tylko kobietom."
            kazuma "…"
            kazuma "Sory źle zabrzmiało"

            luszcz "To jeszcze dziwniejsze…"

            kazuma "Anyway, czas przetransportować mój…"
            kazuma "Gdzie jest mój towar????"
            kazuma "Te dranie!!! Wszystko ukradli!!!"
            kazuma "Wszystko od nowa!!!"
            kazuma "Pewnie jeszcze kogoś po mnie teraz wysłali…"
            kazuma "Pomóż mi kurwa…"
        
        else:
            luszcz "Łatwo z nimi"

            kazuma "W takim razie czas przetransportować mój…"
            kazuma "Gdzie jest mój towar????"
            kazuma "Te dranie!!! Wszystko ukradli!!!"
            kazuma "Wszystko od nowa!!!"
            kazuma "Pewnie jeszcze kogoś po mnie teraz wysłali…"
            kazuma "Pomóż mi kurwa…"

        menu:
            "{b}Inwestuj w kolegę{/b}":
                luszcz "Wiesz co, może schowaj się na razie u mnie w domó."
                luszcz "Wymyślimy tam co robić dalej. Ale jeśli cię tak ścigają to lepiej cię gdzieś chować."
                luszcz "Tu masz klucze."

                kazuma "Wow bratku dzięki."

                luszcz "(Poczułem wdzięczność wylewającą się od Kazumy...)"

                play music "audio/music/mope.mp3"
                scene bg interrogation_room with pushup
                show luszcz prison at slightright
                show bartuch neutral at slightleft
                bartuch "Byłem zdumiony, tym ile mieliście szczęścia."
                bartuch "Ktoś musiał Ci je dostarczyć..."
                bartuch "Kto to był!?"

                if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                    scene bg jezioro with Fade(1.0, 0.5, 1.0, color="#fff")
                else:
                    scene bg jezioro_noc with Fade(1.0, 0.5, 1.0, color="#fff")
                show kazuma neutral at slightright
                show luszcz neutral at slightleft

                $ renpy.pause(0.5)

                $ social_links["kazuma"]["known"] = True
                
                $ renpy.music.set_volume(0.25, delay=0.3)
                show social_credits zorder 15 with dissolve
                play sound "audio/sfx/tarot.mp3"
                $ renpy.pause(14.0)
                hide social_credits with dissolve
                $ renpy.music.set_volume(1.0, delay=0.3)

                play music "audio/music/ryby.mp3"
                stop sound

                kazuma "To ja nie tracę czasu, tylko się zwijam."

                $ kazuma_social_link = 1
                $ kazuma_wybory = 1
                hide kazuma
                show luszcz neutral at center
                luszcz "Ja też powinienem pójść z tego miejsca..."
                if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                    play music "audio/music/pole.mp3"
                else:
                    play music "audio/music/pole_noc.mp3"
                jump granica
                            
            "{b}Powodzenia!!!{/b}":
                luszcz "Hej, przykro że jesteś w takiej sytuacji, ale nie mam teraz czasu na pieprzenie się z policją."
                luszcz "Powodzenia!! Idę ratować skałę!"

                kazuma "A daj spokój, dzięki."
                kazuma "Tobie też powodzenia."

                $ social_links["krystian"]["known"] = True
                $ social_links["krystian"]["max_rank"] = 1
                $ social_links["krystian"]["description"] = "Biedny :("
                $ social_links["krystian"]["background_color"] = "#c01e1e"
                $ social_links["krystian"]["show_meeting"] = False

                $ kazuma_social_link = 10
                $ kazuma_wybory = 1

                if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                    play music "audio/music/pole.mp3"
                else:
                    play music "audio/music/pole_noc.mp3"
                jump granica

label kazuma2:
    if yusuke_social_link == 0:
        if kazuma_social_link >= 1 and kazuma_social_link <= 2 or kazuma_social_link == 12:
            if drukowanko == 1:
                play music "audio/music/drukowanie.mp3"
                scene bg pokoj24 with fade
            else:
                play music "audio/music/pokoj.mp3"
                scene bg pokoj23 with fade
        else:
            if drukowanko == 1:
                play music "audio/music/drukowanie.mp3"
                scene bg pokoj18 with fade
            else:
                play music "audio/music/pokoj.mp3"
                scene bg pokoj17 with fade
        
        show grzesiu makowiec:
            xalign 0.23
            yalign 0.63
        
        show yusuke neutral at slightleft2
        show luszcz neutral right at slightright

        yusuke "Ah… więc to ty musisz być właścicielem tego pomieszczenia."

        luszcz "Dafaq? Kim ty jesteś co ty robisz w moim pokojó?"

        if kazuma_social_link >= 1 and kazuma_social_link <= 2 or kazuma_social_link == 12:
            luszcz "Jeśli dobrze pamiętam zaprosiłem tu tylko jendą osobę…"

            kazuma "Też myślałem że będę tu sam lol"

        yusuke "Gdzie są moje maniery…"
        yusuke "Mam na imię Yusuke."
        yusuke "Jako iż zostałem pozbawiony domu, twoi rodzice zgodzili się przyjąć mnie do końca tygodnia abym mógł rozejrzeć się nad stałym dachem nad głową oraz pracą."
        yusuke "Jednak jako iż nie mają czasu, powierzyli opiekę nade mną tobie."
        yusuke "Możesz zrobić ze mną co zechcesz, mistrzu."

        luszcz "Em… okej? Yusuke."
        luszcz "Czyli zwaliłeś mi się do mojego pokoju?"

        yusuke "Nie będę sprawiał problemów. Zależy mi tylko na ciszy i miejscu na sztalugę."

        luszcz "O, malujesz obrazy?"

        yusuke "Tak, moim planem jest namalować coś na Wielką Wystawę Zwycięstwa w Krakowie. Jeśli mój obraz zostanie zaakceptowany, będę w stanie utrzymać się samemu, w takim razie opuścić twój pokój."
        yusuke "Czasu jest jednak niewiele. Muszę spędzić każdą możliwą chwilę na dopieszczaniu malunku."
        yusuke "Wybacz za moją bezpośredniość, zarówno jak i moje wymagania. Obiecuję że jak tylko mi się uda, odpłacę ci odpowiednią sumę."
        yusuke "Czy mógłbyś pomóc mi znaleźć inspirację do moich obrazów?"

        menu:
            "{b}Nic ci nie pomogę, wynocha z pokojó{/b}":
                $ yusuke_social_link = 10
                luszcz "Hola hola nie bądź taki do przodu bo cię z tyłu zabraknie"
                luszcz "Jestem bardzo zajętym człowiekiem i żaden niebieskowłosy obiekt nie będzie mi się wpieprzał teraz do pokoju"

                yusuke "Ale mistrzu-"

                luszcz "Polecam zacząć rysować furry porno."
                luszcz "Do widzenia."
                luszcz "Panu."

                yusuke "Ah, więc to tak…"
                yusuke "W takim razie się stąd usuwam."
                yusuke "Do widzenia."
                yusuke "Panu."

                $ social_links["yusuke"]["known"] = True
                $ social_links["yusuke"]["max_rank"] = 1
                $ social_links["yusuke"]["background_color"] = "#c01e1e"
                $ social_links["yusuke"]["description"] = "Darmozjada utrzymywać nie będę!"
                $ social_links["yusuke"]["show_meeting"] = False

                if kazuma_social_link >= 1 and kazuma_social_link <= 2 or kazuma_social_link == 12:
                    if drukowanko == 1:
                        scene bg pokoj20
                    else:
                        scene bg pokoj19
                else:
                    if drukowanko == 1:
                        scene bg pokoj2
                    else:
                        scene bg pokoj
                
                show grzesiu makowiec:
                    xalign 0.23
                    yalign 0.63
                
                hide yusuke
                show luszcz neutral right at center

                if kazuma_social_link >= 1 and kazuma_social_link <= 2 or kazuma_social_link == 12:
                    kazuma "Damn ziomuś. Dobrze że mnie nie wywalasz."

                    luszcz "No bo ciebie tutaj sam zaprosiłem."
                    luszcz "A tamto coś…"

                luszcz "Co to miało niby być?"

                show luszcz neutral at slightleft2
                show tata neutral at slightright

                tata "No sory synu chcieliśmy sprawdzić jak byś sobie poradził ze zwierzątkiem domowym."
                tata "Planowaliśmy ci kupić kota na dzień dziecka"

                luszcz "Tato ale nie jestem już dzieckiem!!!"
                luszcz "Zresztą mówiłem wam że ja chcę Allozaura!!"

                tata "Allozaur by cię zjadł synu"
                
                show luszcz blush

                luszcz "Nieee… racja… nie chciałbym tego…."

                tata "Tak my z mamą też byśmy tego nie chcieli"
                tata "Muszę wracać do swoich zajęć papatki."

                show luszcz neutral

                luszcz "Serwus"

                hide tata
                show luszcz neutral at center

                luszcz "(Em.. po co ja tu przyszedłem..?)"

                luszcz "Ah tak"
                luszcz "Kazuma."
                luszcz "Ej Kazuma"

                kazuma "Nazywam się Kazuma."

                luszcz "wiem"
            
            "{b}Jak mogę pomóc?{/b}":
                $ yusuke_social_link = 1
                luszcz "Jaką pomoc masz na myśli?"
                luszcz "Nie rzebym się przechwalał, ale mam w sobie trochę artysty"
                luszcz "Btw najlepsza rzecz jaką narysowałem"
                luszcz "To to:"

                show obraz1 zorder 50 at center
                ""
                hide obraz1

                yusuke "Ah… cóż za piękne dzieło."
                yusuke "W ramach pomocy, chciałbym żebyś zabierał mnie do ciekawych miejsc w okolicy."
                yusuke "Będąc pod opiekądo mojego poprzedniego mistrza miałem zakaz opuszczania domu."
                yusuke "Swoją drogą to przez to że ktoś wyjawił jego nielegalne praktyki jestem teraz bezdomny i bezrobotny."

                luszcz "To bardzo niemiłe ze strony tej osoby"
                luszcz "Jebać ją jebać kapusi"

                yusuke "Widzę że się tu zgadzamy."

                luszcz "Czyli co, mam cię zabierać do rurznych miejsc, a potem ty będziesz sobie malował, a potem się wyprowadzisz?"
                
                yusuke "Jeśli byłbyś taki dobry, i wszystko wyszło zgodnie z planem, to tak."

                luszcz "Dobrze, ale chciałbym ci postawić jeden warónek na to wszystko:"
                luszcz "Czy postawisz się przeciw księdzó w sprawie przyłączenia Skały do Krakowa?"

                yusuke "Ah, słyszałem coś o tym. Ogłaszano to podczas mszy, gdy przechodziłem obok żeby napić się wody święconej."
                yusuke "Oczywiście że stanę po twojej stronie, mistrzu."

                luszcz "(Poczułem pełne zaufanie w moje decyzję ze strony Yusuke...)"

                play music "audio/music/mope.mp3"
                scene bg interrogation_room with pushup
                show luszcz prison at slightright
                show bartuch neutral at slightleft
                bartuch "Byłem zdumiony tym, że do propagandy nie używałeś AI."
                bartuch "W tych czasach, w tej ekonomii!?"
                bartuch "Kto ci rysował propagandę za miskę ryżu!?"
                
                if kazuma_social_link >= 1 and kazuma_social_link <= 2 or kazuma_social_link == 12:
                    if drukowanko == 1:
                        scene bg pokoj24 with Fade(1.0, 0.5, 1.0, color="#fff")
                    else:
                        scene bg pokoj23 with Fade(1.0, 0.5, 1.0, color="#fff")
                else:
                    if drukowanko == 1:
                        scene bg pokoj18 with Fade(1.0, 0.5, 1.0, color="#fff")
                    else:
                        scene bg pokoj17 with Fade(1.0, 0.5, 1.0, color="#fff")
                
                show grzesiu makowiec:
                    xalign 0.23
                    yalign 0.63
                
                show yusuke neutral at slightleft2
                show luszcz neutral right at slightright

                $ renpy.pause(0.5)

                $ social_links["yusuke"]["known"] = True
                
                $ renpy.music.set_volume(0.25, delay=0.3)
                show social_credits zorder 15 with dissolve
                play sound "audio/sfx/tarot.mp3"
                $ renpy.pause(14.0)
                hide social_credits with dissolve
                $ renpy.music.set_volume(1.0, delay=0.3)

                if drukowanko == 1:
                    play music "audio/music/drukowanie.mp3"
                else:
                    play music "audio/music/pokoj.mp3"

                stop sound

                luszcz "No i sigmastycznie."

                yusuke "W takim razie, chciałbyś mnie gdzieś teraz zabrać?"

                luszcz "Nie"
                luszcz "Wrócę do ciebie jak będę miał czas."

                yusuke "Dobrze mistrzu."

                if kazuma_social_link >= 1 and kazuma_social_link <= 2 or kazuma_social_link == 12:
                    if drukowanko == 1:
                        scene bg pokoj22
                    else:
                        scene bg pokoj21
                else:
                    if drukowanko == 1:
                        scene bg pokoj16
                    else:
                        scene bg pokoj15
                
                show grzesiu makowiec:
                    xalign 0.23
                    yalign 0.63
                
                hide yusuke
                show luszcz neutral right at center

                luszcz "(Em.. po co ja tu przyszedłem..?)"

                luszcz "Ah tak"
                luszcz "Kazuma."
                luszcz "Ej Kazuma"

                kazuma "Nazywam się Kazuma."

                luszcz "wiem"

    else:
        if yusuke_social_link >= 1 and yusuke_social_link <= 5:
            if kazuma_social_link >= 1 and kazuma_social_link <= 2 or kazuma_social_link == 12:
                if drukowanko == 1:
                    play music "audio/music/drukowanie.mp3"
                    scene bg pokoj22 with fade
                else:
                    play music "audio/music/pokoj.mp3"
                    scene bg pokoj21 with fade
                
                show grzesiu makowiec:
                    xalign 0.23
                    yalign 0.63
                
                show luszcz neutral right at center
                luszcz "Hej"

        else:
            if yusuke_social_link >= 6:
                if kazuma_social_link >= 1 and kazuma_social_link <= 2 or kazuma_social_link == 12:
                    if drukowanko == 1:
                        play music "audio/music/drukowanie.mp3"
                        scene bg pokoj20 with fade
                    else:
                        play music "audio/music/pokoj.mp3"
                        scene bg pokoj19 with fade
                    
                    show grzesiu makowiec:
                        xalign 0.23
                        yalign 0.63
                        
                    show luszcz neutral right at center
                    luszcz "Hej"

    if yusuke_social_link >= 1 and yusuke_social_link <= 5:
        if drukowanko == 1:
            scene bg pokoj16
        else:
            scene bg pokoj15

    else:
        if drukowanko == 1:
            scene bg pokoj2
        else:
            scene bg pokoj
    
    show grzesiu makowiec:
        xalign 0.23
        yalign 0.63
    
    show kazuma neutral right at slightleft
    show luszcz neutral right at slightright
                
    kazuma "Wait patrz jaki śmieszny obrazek znalazłem"

    show labubu 

    $ renpy.pause(1.5)

    hide labubu

    kazuma "Albo patrz na to"

    show lion 

    $ renpy.pause(1.5)

    hide lion

    kazuma "Literalnie ja"

    luszcz "Masz jakieś pomysły na zarobek?"

    kazuma "Może rzeczywiście pójdę do kasyna."
    kazuma "Klub Seniora ma całą sekcję do gamblingu."
    kazuma "Z moim szczęściem nie ma szans, żeby coś przewalić."
    kazuma "Potrzebowałbym jednak pieniędzy na start."
    kazuma "Podzieliłbyś się? Obiecuję, nie pożałujesz."

    $ config.menu_include_disabled = True
    menu:
        "{b}Kocham gambling!!!!! Daj 2${/b}" if money >= 2:
            $ config.menu_include_disabled = False
            $ money -= 2
            luszcz "Bierz i korzystaj."

            luszcz "(Poczułem ogromną wdzięczność od Kazumy...)"
            $ social_links["kazuma"]["rank"] = 2
            $ social_links["kazuma"]["description"] = "Mamy się spotkać, by zarobić trochę pieniędzy na długi Kazumy..."
            $ social_links["kazuma"]["location"] = "Klub Seniora GROTA"
            $ social_links["kazuma"]["time"] = "16:00 - 22:00"
            show social_credits zorder 15 with dissolve
            $ renpy.pause(2.5)
            hide social_credits with dissolve

            kazuma "Dzięki! To widzimy się w Klubie Seniora!"

            luszcz "Oki"

            $ kazuma_social_link = 2
            $ kazuma_wybory = 1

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
        
        "{b}Nic nie dam{/b}" if money >= 2:
            $ config.menu_include_disabled = False
            luszcz "Nie dam ci nic"
            luszcz "Moje pieniążki"

            kazuma "A w domu mogę zostać?"
            
            luszcz "Możesz"

            kazuma "To będę siedział aż zmienisz zdanie"
            kazuma "I patrzył na obrazki"

            luszcz "Spk"

            $ social_links["kazuma"]["description"] = "Czeka w moim domu, aż dam mu pieniądze do kasyna..."
            $ social_links["kazuma"]["background_color"] = "#151515"

            $ kazuma_social_link = 1
            $ kazuma_wybory = 0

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

label kazuma3:
        scene bg kasyno with fade
        play music "audio/music/kasyno.mp3"
        show luszcz neutral at slightleft
        show kazuma neutral at slightright

        kazuma "Łuszczu! Cześć!"

        luszcz "Cze, jak ci idzie?"

        kazuma "W kasynie zawsze mi idzie dobrze"
        kazuma "Ale gram powoli, żeby nie przyciągać wzroku"

        kazuma "W zasadzie, to już się na mnie trochę gapią…"
        kazuma "Jak boga kocham jeśli ktoś zadzwoni na policję to wykradam wszystkim tutaj gacie"
        kazuma "W tym mężczyznom i tobie"

        luszcz "Dobra chill chill"
        luszcz "Wpadłem na git pomysł"
        luszcz "Co gdybym grał przez chwilę za ciebie? Tak żeby coś poprzegrywać."

        kazuma "Niegłupie"
        kazuma "Tylko skąd wytrzaśniemy teraz ukryte słuchawki i kamerki i wszystko?"

        luszcz "Oj, nie potrzebujemy niczego takiego."
        luszcz "Chodź na chwilę do kibla"

        kazuma "Dobra"

        scene bg black with fade
        scene bg kasyno with fade
        show kazuma czapka at center

        kazuma "…"
        kazuma "Jestem pod wrażeniem że udało ci się tam zmieścić."

        luszcz "Ja też"

        kazuma "Ej a co jak ktoś oglądał ten film i nas rozgryzie?"

        luszcz "Bez przesady. Nikt w kasynie nie spędza ze swoimi dziećmi na tyle czasu żeby oglądać Pixara"

        kazuma "I guess."

        luszcz "Czekaj zrubmy test mówienia."
        luszcz "Nie pżestrasz się."

        kazuma "Okej jestem gotów"

        menu:
            "{b}Powiedz, że masz bombę{/b}":
                kazuma "MAM BOMBE!!!!!"
                kazuma "Sorki mam touretta!!! Hehe!! Chuj!"
                kazuma "…"
                kazuma "(weź się pierdol, co ty sobie myślisz??)"
                kazuma "(żeby mi to było ostatni raz.)"

                luszcz "(Nigdy więcej szpontu, obiecuję.)"
                            
            "{b}Powiedz coś głupiego{/b}":
                kazuma "coś głupiego"

                luszcz "(okej działa)"
                luszcz "(idziemy)"
            
            "{b}Powiedz prawdę{/b}":
                kazuma "KOCHAM DUŻE MĘSKIE KUTASY!!!"
                kazuma "(Co ty robisz??!!!)"

                luszcz "(mówię prawdę..)"

                kazuma "(To mów ją sobie w swoim imienu!!)"

                show saul neutral at left
                show kazuma czapka at slightright

                saul "Dzień dobry"
                saul "Może usiądzie pan ze mną na drineczka?"

                kazuma "Tak, chętn-"
                kazuma "NIE, nie jestem zainteresowany."

                saul "To po kiego się tak wydzierasz"
                saul "męskie dziwki…"

                hide saul
                show kazuma czapka at center

                kazuma "Dobra weźmy się za bizes a nie kurde tego ten."
            
            "{b}Zacytuj Biblię{/b}" if biblia == 1:
                kazuma "“Jeśli się bić będą mężczyźni, mężczyzna i jego brat, i zbliży się żona jednego z nich i - chcąc wyrwać męża z rąk bijącego - wyciągnie rękę i chwyci go za części wstydliwe, odetniesz jej rękę, nie będzie twe oko miało litości.”"
                kazuma "Jana 20: 8-9"
                kazuma "Czy mogę dostać amen?"
                
                show saul neutral at left
                show kazuma czapka at slightright

                saul "Amen!"

                hide saul
                show kazuma czapka at center

                kazuma "(amen!)"
                kazuma "(dobra, chodźmy)"
        
        scene bg kasyno2
        show poker at left
        show kazuma czapka at slightright

        kazuma "(o, ta gierka jest całkiem prosta, myślę że sobie poradzisz)"

        luszcz "(ej grałem w to gdzieś!)"

        kasyn "Dzień dobry, pan chce zagrać w Knucklebones?"

        kazuma "Chciałbym."
        kazuma "Dobrze, tłumaczyć panu zasady?"
        kazuma "Nie, znam je"

        "{i}jak nie znasz to sobie wyguglaj lol{/i}"

        kasyn "Jak pan wygra to podwajamy kwotę, gdy przegra to zabieramy co pan dał."
        kasyn "Z jaką kwotą gramy?"

        kazuma "Jeden portfel."

        kasyn "Dobrze. Powodzenia."

        play music "audio/music/knuclebones.mp3"
        jump play_knucklebones


        label wygranko_kasyno:
            play music "audio/music/kasyno.mp3"
            kasyn "Gratuluję, oto pański portfel oraz drugi za wygraną."

            $ money += 1
            "{i}*1 Portfel został dodany do ekwipunku*{/i}"

            kazuma "A dziękuję."

            scene bg kasyno
            show kazuma czapka at center

            kazuma "(co ty robisz??? Miałeś przegrać?????)"

            luszcz "(o borze zapomniałem)"

            kazuma "(dobra… i tak mam już wystarczająco dużo chajsu…)"
            kazuma "(chodźmy wymienić moje żetony)"

            jump kasyneczek


        label przegranko_kasyno:
            play music "audio/music/kasyno.mp3"
            kasyn "Przykro mi, pański potfel teraz należy do mnie."
            kasyn "(haha przegryw)"

            scene bg kasyno
            show kazuma czapka at center
            
            kazuma "(dobra dzięki, myślę że będę teraz dla nich czysty.)"
            kazuma "(chodźmy wymienić moje żetony)"

            jump kasyneczek
        
        label kasyneczek:
            scene bg kasyno4
            show kazuma czapka right at slightleft

            kazuma "Witam chciałem wymienić moje żetony na pienionżki"
            
            scene bg kasyno6
            show kazuma czapka right at slightleft
            with hpunch

            nu "……"
            nu "(Chryste panie…)"
            nu "(Chyba muszę to zgłosić szefowej…)"
            nu "Już proszę pana, tylko do toalety pójdę"

            kazuma "Oczywiście, nie ma problemu"

            scene bg kasyno7
            show kazuma czapka right at slightleft
            if eminem_sojusznik == 1:
                show eminem neutral at right
                cid "Ej bo ja ją chyba skąś kojarzę"
                cid "Tylko nie wiem skąd..."
                cid "ewentualnie coś mi się powaliło"
                cid "Za dużo kręci się wokół mnie kobiet"

                luszcz "(No kobiety mega fujka)"
                luszcz "(Jakby chociaż miały duże kutasy)"
                luszcz "(ehhh no nic, oby tylko nie poszła nas zgłosić)"
            
            else:
                luszcz "(przygłupie a co jak poszła to zgłosić?)"

                kazuma "(dobra racja, ale przecież jej nie zatrzymam)"

            scene bg kasyno5 with fade
            show gamma neutral at center 
            show nu neutral at right

            gamma "…wiesz że ja jestem tu zajęta!"
            gamma "Następnym razem musisz pukać!!"

            nu "Dobrze, przepraszam…"
            nu "Ale, sprawa jest poważna!"
            nu "Jeden z klientów, Kazuma, właśnie chce wymienić żetony na kwotę dwustu stu trzech tysięcy siedemset portfeli!"

            gamma "Co?! Czym ja będę teraz inwestować w sztuczną inteligencję?"
            gamma "Zresztą, jakim cudem go jeszcze nie czmychnęliście?"

            nu "Nie było podstaw, wszystko wygrał uczciwie"

            gamma "Dobra dość, biorę sprawy w swoje ręce"

            scene bg kasyno7 with fade
            show kazuma czapka right at slightleft

            luszcz "(Myślisz że sra czy siura)"

            kazuma "(Jakbyś spytał minutę temu to bym powiedział że siura, ale już przekroczyła granicę czasową.)"

            luszcz "(Nie no słuchaj)"
            luszcz "(Nie masz tak czasem, że mega dużo wypijesz, i mega długo trzymasz, a potem jak siadasz na kiblu to nie przestaje lać?)"

            scene bg kasyno6
            show kazuma czapka right at slightleft

            nu "Przepraszam, mogło chwilę zająć."

            kazuma "Siórała pani czy srała?"

            nu "Proszę pana proszę się zachowywać!"

            luszcz "(na pewno siurała!)"

            kazuma "Jejku, przepraszam, to moje tiki."
            kazuma "(wykastruję cię jak to się skończy)"

            nu "Em, w takim razie nie ma problemu."
            nu "Znaczy w sumie jest…"
            nu "Nie możemy panu dziś wydać portfeli…"
            nu "Może spróbuje pan jutro?"

            kazuma "O czym pani gada? Żadne kasyno tak nie operuje…"

            nu "Em… dobra, walić"
            nu "Pewnie i tak już mi za nic nie zapłaci"
            nu "Szefowa uciekła ze wszystkimi portfelami."
            nu "Chce pan żebym zadzwoniła dla pana na policję?"

            kazuma "Nie! Proszę nie dzwonić!"

            nu "…?"
            nu "Dobrze, w takim razie miłego dnia, ja się w to nie mieszam."

            kazuma "Miłego."

            luszcz "(chodźmy szybko na zewnątrz, morze jeszcze nie odjechała!)"

            if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                scene bg grota
            else:
                scene bg grota_noc
            show kazuma czapka at center
            if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                play music "audio/music/pole.mp3"
            else:
                play music "audio/music/pole_noc.mp3"

            kazuma "NIENAWIDZĘ CZARNYCH!!!"
            kazuma "(Dobra, wyłaź już z tej czapy)"

            luszcz "(Tak myślałem, rze to ostatnia szansa)"

            show kazuma neutral at slightright
            show luszcz neutral at slightleft
            with hpunch

            luszcz "Kurde… pewnie już odjechała…"

            show luszcz neutral at center
            show kazuma neutral right at left
            show grzesiu pistolet at right
            with vpunch

            grzes "Panowie!"
            grzes "Ani kroku dalej!"
            grzes "Jeśli wam życie miłe"
            
            luszcz "Grzegoż co ty robisz?!"

            kazuma "To ten robak z jeziora??"

            grzes "Spokojnie… nikomu nic się nie stanie"
            grzes "Tylko oddajcie wszystko co tam wygraliście."

            luszcz "Ty?! Przeciwko mnie?!"
            luszcz "Ufałem ci Grzegorz…"

            kazuma "To ty zadzwoniłeś na gliny nad jeziorem??"
            kazuma "Zasrany kapuś…"

            grzes "Biznes to biznes."
            grzes "Chajs albo śmierć."

            kazuma "(łuszczu, przecież my nie mamy chajsu…)"
            kazuma "(co robimy?)"

            menu:
                "{b}Zabij karalucha{/b}":
                    $ grzegorz = 2
                    $ kazuma_social_link = 10
                    luszcz "Uwaga!"

                    "{i}Łuszczu szybkim ruchem próbuje zaatakować Grzesia{/i}"

                    grzes "Piu piu!!!!!"

                    play sound "audio/sfx/gun.mp3"
                    with vpunch

                    show kazuma strzal right

                    kazuma "Ała kurwa!!!!"

                    hide grzesiu
                    show luszcz neutral right at slightright
                    show kazuma strzal right at slightleft
                    $ social_links["grzes"]["known"] = 1

                    kazuma "aaaaaa krew jest wszędzie aaaa!!!"

                    luszcz "Kamzuma!!!!"
                    if gotka_social_link > 10 or gotka_social_link < 10:
                        luszcz "Mósimy cię zabrać do lekaża!!"

                        kazuma "No… kurcze rzeczywiście…"
                    else:
                        luszcz "Mósimy cię zabrać do leka..."

                        kazuma "..?"

                        luszcz "Właśnie sobie przypomniałem że jedyny lekarz w Skale nie żyje..."

                        kazuma "..."

                        luszcz "No cóż, przynajmniej zakopię Cię w jakimś ładnym miejscu"

                        kazuma "😢"

                        play sound "audio/sfx/traveling.mp3" 
                        scene bg black with fade
                        play music "audio/music/natura.mp3"
                        $ rynek = 0
                        $ sloneczna = 0
                        $ alejka = 0
                        $ parking = 0
                        $ wolbromska = 0
                        $ bohaterow_wrzesnia = 0
                        $ lipowa = 1
                        $ granica = 0

                        if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                            scene bg cmentarz_zydowski with fade
                        else:
                            scene bg cmentarz_zydowski_noc with fade

                        show luszcz neutral at center
                        $ kazuma_social_link = 100
                        $ kazuma_wybory = 10
                        $ social_links["kazuma"]["rank"] = 3
                        $ social_links["kazuma"]["description"] = "RIP Kazuma."
                        $ social_links["kazuma"]["background_color"] = "#770808"
                        $ social_links["kazuma"]["show_meeting"] = False

                        luszcz "Ehhhh, spoczywaj w pokoju przyjacielu!"
                        luszcz "Tutaj powinno być Ci dobrze"
                        luszcz "Choć wiem, ze nie byłeś żydem, to jednak twoja smykałka do interesów łączyła Cię z nimi bardziej niż z jakimkolwiek innym narodem!"
                        luszcz "Sayonara"

                        hide luszcz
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

                    jump gotka7
                
                "{b}Okradziono nas!{/b}":
                    $ grzegorz = 3
                    $ social_links["gotka"]["max_rank"] -= 1
                    if social_links["gotka"]["rank"] == social_links["gotka"]["max_rank"]:
                        $ social_links["gotka"]["show_meeting"] = False
                        if gotka_social_link > 10 or gotka_social_link < 10:
                            if gotka_szpont == 1:
                                $ social_links["gotka"]["description"] = "Nie ma na świecie nic lepszego niż dobra Gotka!"
                            else:
                                if gotka_social_link < 3:
                                    $ social_links["gotka"]["description"] = "Chyba nie uda mi się jej poderwać jednak..."
                                else:
                                    $ social_links["gotka"]["description"] = "Gotka wspaniała, tylko zasady kurwy."
                                    
                    luszcz "Grzesio, ziomek, dałbym wszystko ale mam póste kieszenie!"
                    luszcz "Szefowa jak odkryła ile wygraliśmy uciekła ze wszystkim!!"

                    if urban_sojusznik == 1:
                        show luszcz neutral at slightleft
                        show urban neutral at center
                        urban "Tak było!"
                        urban "Nie zmyślam."
                        hide urban 
                        show luszcz neutral at center

                    grzes "Hm…"
                    grzes "No w sumie widziałem jakąś babkę odjeżdżającą z pełnymi worami."
                    grzes "…"
                    grzes "Pojechała w stronę granicy. Chce opuścić Skałę."
                    grzes "Macie ostatnią szansę. Jak jej nie złapiecie to powiadamiam psy o twoim koledze."

                    kazuma "Pierdol sie!!!"
                    
                    luszcz "Dobra to Kazuma dawaj szybko"

                    kazuma "Ja jestem Kazuma."

                    play sound "audio/sfx/traveling.mp3" 
                    $ rynek = 0
                    $ sloneczna = 0
                    $ alejka = 0
                    $ parking = 0
                    $ wolbromska = 0
                    $ bohaterow_wrzesnia = 0
                    $ lipowa = 0
                    $ granica = 1
                    if timer >= 360 and timer <= 1200:       
                        scene bg black with fade
                        scene bg granica with fade

                    if timer >= 1800 and timer <= 2640:
                        scene bg black with fade
                        scene bg granica2 with fade

                    if timer >= 3240 and timer <= 4080:
                        scene bg black with fade
                        scene bg granica3 with fade

                    if timer >= 4680 and timer <= 5520:
                        scene bg black with fade
                        scene bg granica4 with fade

                    if timer >= 6120 and timer <= 6960:
                        scene bg black with fade
                        scene bg granica5 with fade

                    if timer >= 7560 and timer <= 8400:
                        scene bg black with fade
                        scene bg granica6 with fade

                    if timer >= 9000 and timer <= 9840:
                        scene bg black with fade
                        scene bg granica7 with fade

                    if timer >= 10440 and timer <= 11280:
                        scene bg black with fade
                        scene bg granica8 with fade

                    if timer > 1200 and timer < 1800:       
                        scene bg black with fade
                        scene bg granica_noc with fade

                    if  timer > 2640 and timer < 3240:
                        scene bg black with fade
                        scene bg granica2_noc with fade

                    if  timer > 4080 and timer < 4680:
                        scene bg black with fade
                        scene bg granica3_noc with fade

                    if  timer > 5520 and timer < 6120:
                        scene bg black with fade
                        scene bg granica4_noc with fade

                    if  timer > 6960 and timer < 7560:
                        scene bg black with fade
                        scene bg granica5_noc with fade

                    if  timer > 8400 and timer < 9000:
                        scene bg black with fade
                        scene bg granica6_noc with fade

                    if  timer > 9840 and timer < 10440:
                        scene bg black with fade
                        scene bg granica7_noc with fade

                    if  timer > 11280:
                        scene bg black with fade
                        scene bg granica8_noc with fade
                    
                    show auto zorder 9
                    
                    show gamma neutral zorder 10 at center
                    show trump neutral zorder 10:
                        xalign 1.1
                        yalign 1.0

                    gamma "Ktoś idzie… Czy to mechanik??"

                    trump "Oby, bo to auto mi działa na nerwy"
                    trump "Jeszcze chwila i sam się nim zajmę."

                    gamma "Nie ruszaj SUBARU!!!" with vpunch
                    gamma "On tak bardzo cierpi!"

                    show gamma neutral right zorder 10 

                    gamma "No już Subaru już, spokojnie jesteś już bezpieczny"
                    gamma "Tym razem nie umrzesz obiecuję Ci"

                    if eminem_sojusznik == 0:
                        show kazuma neutral right zorder 10 at slightleft
                        show luszcz neutral zorder 10 at left
                        show gamma neutral right zorder 10 at slightright

                        kazuma "Kobieto oddawaj nasz chajs!!!"

                        gamma "Niczego nie oddam wszystko moje!!!"
                        
                        trump "Ah.. dobra rozumiem"
                        trump "Nie chce mi się. Idę jeść koty z kolegami i gwałcić małe dzieci na wyspie"

                        hide trump

                        gamma "Myślicie że można sobie od tak wejść do kasyna i zarobić!! Kasyno jest do zabawy a nie do zarabiania!"

                        luszcz "Nieprawda!!! Do zabawy i do zarabiania!"

                        kazuma "Dawaj chajs!"

                        gamma "Po moim trupie!"
                        gamma "Jeśli chcecie je dostać, najpierw musicie się przedrzeć przeze mnie!"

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

                        jump fight171
                    
                    else:
                        show kazuma neutral right zorder 10:
                            xalign 0.18
                            yalign 1.0
                        show luszcz neutral zorder 10:
                            xalign -0.1
                            yalign 1.0
                        show gamma neutral right zorder 10 at slightright

                        kazuma "Kobieto oddawaj nasz chajs!!!"

                        show eminem neutral right zorder 10:
                            xalign 0.4
                            yalign 1.0

                        cid "Chwila czy ty przypadkiem nie jesteś eeeee..."
                        cid "A jak Alfa..."
                        cid "B jak Beta..."
                        cid "C jak Ciota..."
                        cid "D jak Delta..."
                        cid "E jak Epsilon..."
                        cid "Chwila, chwila, bo Eta też jest na E..!"
                        cid "Coś zjebałem chyba trudno idźmy dalej"
                        cid "F jak Duży Męski Fiut"
                        
                        luszcz "Ahhh jak ja kocham duże męskie fiuty"

                        cid "Cichaj! Ja tu liczę!"
                        cid "..."
                        cid "..."
                        cid "No i zapomniałem wielkie dzięki!!!"
                        cid "Teraz muszę od początku liczyć"
                        cid "Ehh okej dobra więc, A jak Alfa..."
                        cid "B jak Be... chwila stop przecież są jeszcze te śmieszne polskie znaczki!"
                        cid "dobra to teraz Ą"
                        cid "Ą jak eeee yyyy eeee..."
                        cid "Ą jak ąaha!"
                        cid "Ahh ta głupia plaża"
                        cid "zawsze zapominam ją obstawić"
                        cid "ale no wracając"
                        cid "B jak Beta..."
                        cid "C jak Ciota..."
                        cid "Ć jak Ćeská republika..."
                        cid "albo po prostu pepiczki"
                        cid "D jak Delta..."
                        cid "E jak Epsilon lub Eta"
                        cid "ewentualnie Epstein"
                        cid "Ę jak Ękaliptus"
                        cid "F jak Duży Męski Fiut"

                        luszcz "koch..."

                        cid "G jak Gamma!"
                        cid "Tak! Już pamiętam ty jesteś Gamma co nie!?"

                        gamma "..."
                        gamma "A ty kurwa skąd to wiesz!?"
                        gamma "Pewnie jesteś z kultu Diablosa!"

                        cid "Nie, nie gamma spójrz to ja Cid twój, twój wybawca"

                        gamma "Mój wybawca nie żyje!"

                        cid "Jak nie żyje, przecież tu jestem spójrz no stoję tu przed tobą!"

                        gamma "Kłamiesz!"
                        gamma "Mój pan, mój wybawca miał dwie ręce i mega aure!"

                        luszcz "..."

                        gamma "I i i do tego nigdy przenigdy nie zapomniałby mojego imienia!"

                        cid "Ej no weź no czasami się to zdarza..."
                        cid "Nie masz czasami tak, że podchodzisz do kogoś zagadać, ale akurat wyleciał ci jego numer z głowy więc krzyczysz jakieś cool niemieckie słówko typu “Arbeiten!” i odchodzisz?"

                        gamma "..."
                        gamma "Nie? Ktoś tak ma na seriO!?"

                        cid "..."
                        cid "Dobra, ale no musisz mi uwierzyć!"

                        gamma "Nie!"
                        gamma "Nigdy Ci nie uwierzę!"
                        gamma "Pewnie to ty zabiłeś mojego wybawce i dlatego, aż tyle wiesz!"
                        gamma "Pomszczę cię mój Panie!"

                        trump "Ah.. dobra rozumiem"
                        trump "Nie chce mi się. Idę jeść koty z kolegami i gwałcić małe dzieci na wyspie"
                        hide trump
                        show gamma neutral right zorder 10 at right 

                        cid "..."
                        cid "Ehhh chyba czas na walkę"

                        $ kazuma_sojusznik = 1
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

                        jump fight171
                    
                    label after_fight171:
                        $ kazuma_sojusznik = 0
                        $ liczba_sojusznikow -= 1
                        $ kazuma_nic = 5
                        if kazuma_klata == 5:
                            $ kazuma_klata = 1
                            $ klata_liczba += 1
                            $ kazuma_hp -= 7
                        if ring == 5:
                            $ ring = 1
                        if vr == 5:
                            $ vr = 1
                        if memy == 5:
                            $ memy = 1
                        if ziemia == 5:
                            $ ziemia = 1
                        if zloty == 5:
                            $ zloty = 1
                        if nogi == 5:
                            $ nogi = 1
                            $ kazuma_hp -= 15
                        
                        if kazuma_przepychaczka == 5:
                            $ kazuma_min_attack -= 2
                            $ kazuma_max_attack -= 2
                            $ kazuma_przepychaczka = 1
                            $ przepychaczka_liczba += 1
                            $ chunchunmaru = 5
                            $ kazuma_min_attack += 0
                            $ kazuma_max_attack += 6
                        
                        if stop == 5:
                            $ kazuma_min_attack -= 1
                            $ kazuma_max_attack -= 4
                            $ stop = 1
                            $ chunchunmaru = 5
                            $ kazuma_min_attack += 0
                            $ kazuma_max_attack += 6
                        
                        if miecz_swietlny == 5:
                            $ kazuma_min_attack -= 3
                            $ kazuma_max_attack -= 2
                            $ miecz_swietlny = 1
                            $ chunchunmaru = 5
                            $ kazuma_min_attack += 0
                            $ kazuma_max_attack += 6
                        
                        if ostrza_chaosu == 5:
                            $ kazuma_min_attack -= 0
                            $ kazuma_max_attack -= 1
                            $ ostrza_chaosu = 1
                            $ chunchunmaru = 5
                            $ kazuma_min_attack += 0
                            $ kazuma_max_attack += 6
                        
                        if patyk == 5:
                            $ kazuma_min_attack -= 1
                            $ kazuma_max_attack -= 3
                            $ patyk = 1
                            $ chunchunmaru = 5
                            $ kazuma_min_attack += 0
                            $ kazuma_max_attack += 6
                        
                        if bazooka == 5:
                            $ kazuma_min_attack -= 1
                            $ kazuma_max_attack -= 1
                            $ bazooka = 1
                            $ chunchunmaru = 5
                            $ kazuma_min_attack += 0
                            $ kazuma_max_attack += 6
                        
                        if miecz3d == 5:
                            $ kazuma_min_attack -= 2
                            $ kazuma_max_attack -= 3
                            $ miecz3d = 1
                            $ chunchunmaru = 5
                            $ kazuma_min_attack += 0
                            $ kazuma_max_attack += 6

                        $ rynek = 0
                        $ sloneczna = 0
                        $ alejka = 0
                        $ parking = 0
                        $ wolbromska = 0
                        $ bohaterow_wrzesnia = 0
                        $ lipowa = 0
                        $ granica = 1
                        if timer >= 360 and timer <= 1200:       
                            scene bg black with fade
                            scene bg granica with fade

                        if timer >= 1800 and timer <= 2640:
                            scene bg black with fade
                            scene bg granica2 with fade

                        if timer >= 3240 and timer <= 4080:
                            scene bg black with fade
                            scene bg granica3 with fade

                        if timer >= 4680 and timer <= 5520:
                            scene bg black with fade
                            scene bg granica4 with fade

                        if timer >= 6120 and timer <= 6960:
                            scene bg black with fade
                            scene bg granica5 with fade

                        if timer >= 7560 and timer <= 8400:
                            scene bg black with fade
                            scene bg granica6 with fade

                        if timer >= 9000 and timer <= 9840:
                            scene bg black with fade
                            scene bg granica7 with fade

                        if timer >= 10440 and timer <= 11280:
                            scene bg black with fade
                            scene bg granica8 with fade

                        if timer > 1200 and timer < 1800:       
                            scene bg black with fade
                            scene bg granica_noc with fade

                        if  timer > 2640 and timer < 3240:
                            scene bg black with fade
                            scene bg granica2_noc with fade

                        if  timer > 4080 and timer < 4680:
                            scene bg black with fade
                            scene bg granica3_noc with fade

                        if  timer > 5520 and timer < 6120:
                            scene bg black with fade
                            scene bg granica4_noc with fade

                        if  timer > 6960 and timer < 7560:
                            scene bg black with fade
                            scene bg granica5_noc with fade

                        if  timer > 8400 and timer < 9000:
                            scene bg black with fade
                            scene bg granica6_noc with fade

                        if  timer > 9840 and timer < 10440:
                            scene bg black with fade
                            scene bg granica7_noc with fade

                        if  timer > 11280:
                            scene bg black with fade
                            scene bg granica8_noc with fade
                        
                        if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                            play music "audio/music/pole.mp3"
                        else:
                            play music "audio/music/pole_noc.mp3"
                        
                        show auto zorder 9
                        show gamma dead zorder 11
                        
                        if eminem_sojusznik == 0:
                            show kazuma neutral zorder 11 at slightright
                            show luszcz neutral zorder 11 at left

                            if fight171_przegranko < 12:
                                $ teamlvl = teamlvl + 250 - 15*fight171_przegranko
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
                            $ fight171_przegranko = 0
                            luszcz "Łatwo z tobą!!"

                            gamma "Chuj wam w dupe!!"

                            play sound "audio/sfx/chanuka.mp3" 
                            show fir zorder 10
                            show kazuma neutral zorder 11 at right
                            show luszcz neutral right zorder 11 at slightright

                            $ renpy.pause(1.0)
                            hide fir

                            play sound "audio/sfx/boom.mp3" 
                            show bu zorder 10

                            $ renpy.pause(0.1)
                            hide bu
                            hide auto

                            show auto2 zorder 9

                            luszcz "Ej wtf po co to było???"

                            kazuma "Uczciwie cię zabiliśmy!"

                            gamma "Nie ma tak że ja przegrywam a inni zyskują!"
                            gamma "Gnijcie sobie frajerzy!"

                            show gamma dead2
                        
                        else:  
                            show kazuma neutral zorder 11 at slightright
                            show luszcz neutral zorder 11 at left

                            if fight171_przegranko < 12:
                                $ teamlvl = teamlvl + 250 - 15*fight171_przegranko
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
                            
                            $ fight171_przegranko = 0
                            luszcz "Łatwo z tobą!!"

                            gamma "Chuj wam w dupe!! Nie będzie kult diablosa pluł nam w twarz!"

                            play sound "audio/sfx/chanuka.mp3" 
                            show fir zorder 10
                            show kazuma neutral zorder 11 at right
                            show luszcz neutral right zorder 11 at slightright

                            $ renpy.pause(1.0)
                            hide fir

                            play sound "audio/sfx/boom.mp3" 
                            show bu zorder 10

                            $ renpy.pause(0.1)
                            hide bu
                            hide auto

                            show auto2 zorder 9

                            luszcz "Ej wtf no i po co to było???"

                            kazuma "Uczciwie cię zabiliśmy!"

                            gamma "Nieprawda! Wy z Kultu Diablosa nie jesteście uczciwi!"

                            luszcz "Ale my nie jesteśmy z kultu diablosa..."

                            gamma "Nie kłam, ja wiem i będe walczyła z wami do końca życ..."
                        
                            show gamma dead2

                            luszcz "No i nie żyje"
                        
                        kazuma "Gupia dziwka…"

                        luszcz "Gszegorz nas zamordóje…"
                        luszcz "… "

                        show grzesiu neutral zorder 11 at left

                        grzes "Ej panowie sory że tak późno"
                        grzes "Odbierałem makowce"
                        grzes "Jak tam pieniądze?"

                        kazuma "Kurrrrwaaaa…."

                        luszcz "Grzegorz, stłukliśmy ją na kwaśne jabłko, ale zamiast przyjąć Gamma postanowiła spalić auto z całym chajsem…"
                        luszcz "Zrobiliśmy co mogliśmy!"

                        grzes "Hm…"
                        grzes "Tak bardzo jak uwielbiam udupiać innych dla własnego zysku…"
                        grzes "Nigdy nie rozumiałem krzywdzenia ludzi bez powodu."
                        grzes "Przecież i tak już nie żyje… na co jej to było…"
                        grzes "…"
                        grzes "… … …"
                        grzes "Ej panowie."
                        grzes "Może… wykorzystajmy jej ciało"

                        menu:
                            "{b}nie?????{/b}":
                                luszcz "Co ty pierdolisz??? Fuj???"

                                kazuma "Nooo…. Dosłownie…"
                            
                            "{b}oki{/b}":
                                luszcz "W sumie czemó nie hehe"

                                kazuma "Ahh zawsze chciałem czegoś takiego spróbować"

                                grzes "Nie, boże, debile"

                        grzes "Nie o to mi chodziło idioci"
                        grzes "Mam kontakty"
                        grzes "Możemy sprzedać jej ciało na części"
                        grzes "Nikt się nie dowie."
                        grzes "A część zysku oddam ci, Kazuma, na spłacenie tamtego długu za który cię ścigają."

                        kazuma "Mam na imie Kazuma."

                        grzes "Wiem."
                        grzes "Wszyscy wygrywają. Podoba wam się taki plan?"

                        kazuma "No dla mnie cacy"

                        luszcz "Ja tó jestem dla kolegi więc oczywiście że tak."

                        grzes "To w takim razie panowie. Zmywamy się."
                        grzes "Zajmę się samochodem zanim Pomarańcza wróci."
                        grzes "Oczy widzą uszy słyszą usta milczą."

                        luszcz "(Poczułem minimalną nić porozumienia kiełkującą między mną a Grzesiem...)"

                        play music "audio/music/mope.mp3"
                        scene bg interrogation_room with pushup
                        show luszcz prison at slightright
                        show bartuch neutral at slightleft
                        bartuch "Byłem zdumiony, twoją przebiegłością i sprytem."
                        bartuch "Ktoś musiał cię tego nauczyć..."
                        bartuch "Kto to był!?"

                        if timer >= 360 and timer <= 1200:       
                            scene bg black with Fade(1.0, 0.5, 1.0, color="#fff")
                            scene bg granica with Fade(1.0, 0.5, 1.0, color="#fff")

                        if timer >= 1800 and timer <= 2640:
                            scene bg black with Fade(1.0, 0.5, 1.0, color="#fff")
                            scene bg granica2 with Fade(1.0, 0.5, 1.0, color="#fff")

                        if timer >= 3240 and timer <= 4080:
                            scene bg black with Fade(1.0, 0.5, 1.0, color="#fff")
                            scene bg granica3 with Fade(1.0, 0.5, 1.0, color="#fff")

                        if timer >= 4680 and timer <= 5520:
                            scene bg black with Fade(1.0, 0.5, 1.0, color="#fff")
                            scene bg granica4 with Fade(1.0, 0.5, 1.0, color="#fff")

                        if timer >= 6120 and timer <= 6960:
                            scene bg black with Fade(1.0, 0.5, 1.0, color="#fff")
                            scene bg granica5 with Fade(1.0, 0.5, 1.0, color="#fff")

                        if timer >= 7560 and timer <= 8400:
                            scene bg black with Fade(1.0, 0.5, 1.0, color="#fff")
                            scene bg granica6 with Fade(1.0, 0.5, 1.0, color="#fff")

                        if timer >= 9000 and timer <= 9840:
                            scene bg black with Fade(1.0, 0.5, 1.0, color="#fff")
                            scene bg granica7 with Fade(1.0, 0.5, 1.0, color="#fff")

                        if timer >= 10440 and timer <= 11280:
                            scene bg black with Fade(1.0, 0.5, 1.0, color="#fff")
                            scene bg granica8 with Fade(1.0, 0.5, 1.0, color="#fff")

                        if timer > 1200 and timer < 1800:       
                            scene bg black with Fade(1.0, 0.5, 1.0, color="#fff")
                            scene bg granica_noc with Fade(1.0, 0.5, 1.0, color="#fff")

                        if  timer > 2640 and timer < 3240:
                            scene bg black with Fade(1.0, 0.5, 1.0, color="#fff")
                            scene bg granica2_noc with Fade(1.0, 0.5, 1.0, color="#fff")

                        if  timer > 4080 and timer < 4680:
                            scene bg black with Fade(1.0, 0.5, 1.0, color="#fff")
                            scene bg granica3_noc with Fade(1.0, 0.5, 1.0, color="#fff")

                        if  timer > 5520 and timer < 6120:
                            scene bg black with Fade(1.0, 0.5, 1.0, color="#fff")
                            scene bg granica4_noc with Fade(1.0, 0.5, 1.0, color="#fff")

                        if  timer > 6960 and timer < 7560:
                            scene bg black with Fade(1.0, 0.5, 1.0, color="#fff")
                            scene bg granica5_noc with Fade(1.0, 0.5, 1.0, color="#fff")

                        if  timer > 8400 and timer < 9000:
                            scene bg black with Fade(1.0, 0.5, 1.0, color="#fff")
                            scene bg granica6_noc with Fade(1.0, 0.5, 1.0, color="#fff")

                        if  timer > 9840 and timer < 10440:
                            scene bg black with Fade(1.0, 0.5, 1.0, color="#fff")
                            scene bg granica7_noc with Fade(1.0, 0.5, 1.0, color="#fff")

                        if  timer > 11280:
                            scene bg black with Fade(1.0, 0.5, 1.0, color="#fff")
                            scene bg granica8_noc with Fade(1.0, 0.5, 1.0, color="#fff")
                        show kazuma neutral zorder 11 at right
                        show luszcz neutral right zorder 11 at slightright
                        show auto2 zorder 9
                        show gamma dead2
                        show grzesiu neutral zorder 11 at left
                        $ renpy.pause(0.5)

                        $ social_links["grzes"]["known"] = True
                        $ social_links["grzes"]["background_color"] = "#151515"
                        $ social_links["grzes"]["description"] = "Śliski typ."
                        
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

                        luszcz "Jesteś ostatnią osobą do muwienia takich rzeczy, ale spoko."

                        kazuma "To siema."

                        play sound "audio/sfx/traveling.mp3" 
                        $ rynek = 0
                        $ sloneczna = 0
                        $ alejka = 0
                        $ parking = 0
                        $ wolbromska = 0
                        $ bohaterow_wrzesnia = 0
                        $ lipowa = 1
                        $ granica = 0
                        if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                            scene bg black with fade
                            scene bg lipowa with fade
                        else:
                            scene bg black with fade
                            scene bg lipowa_noc with fade
                            play music "audio/music/pole_noc.mp3"
                        
                        show luszcz neutral at slightleft
                        show kazuma neutral at slightright

                        kazuma "Uff… zasrany cwel z tego karalucha ale przynajmniej rozwiązał sprawę…"

                        luszcz "Będę mósiał go naprostować jak to wszystko się skończy"
                        luszcz "Nie wiedziałem że się zrobił takim rozwydrzonym kapósiem"

                        kazuma "Ej to, póki dalej jestem na oczach policji, mogę ci dalej towarzyszyć?"
                        kazuma "Potrzebuję kogoś kto mnie będzie krył, plus, chętnie ci pomogę w ratowaniu Skały."

                        menu:
                            "{b}Chodź ze mną{/b}":
                                luszcz "Dobra, nie będę kłamał, twóje UMIEJĘTN0ŚCI są dość przydatne."

                                kazuma "cnie"

                                luszcz "(Poczułem zaufanie jakim obdarzył mnie Kazuma...)"
                                $ social_links["kazuma"]["rank"] = 3
                                $ social_links["kazuma"]["description"] = "Lepszy Kazuma w garści niż urząd skarbowy na dachu."
                                $ social_links["kazuma"]["background_color"] = "#2326cc"
                                $ social_links["kazuma"]["show_meeting"] = False
                                show social_credits zorder 15 with dissolve
                                $ renpy.pause(2.5)
                                hide social_credits with dissolve

                                luszcz "To możesz do mnie dołączyć."

                                kazuma "sigmastycznie."

                                $ kazuma_sojusznik = 1
                                $ liczba_sojusznikow += 1
                                $ kazuma_wybory = 2
                                $ kazuma_social_link = 3
                                                            
                            "{b}Dasz sobie radę{/b}":
                                luszcz "Oj tam dasz sobie radę"
                                luszcz "Do końca tygodnia psy tu jeszcze nie będą grasowały, a do wtedy Grzesio na pewno coś ogarnie"

                                kazuma "No w sumie rel"
                                kazuma "Niech będzie"

                                luszcz "(Poczułem wdzięczność od Kazumy...)"
                                $ social_links["kazuma"]["rank"] = 3
                                $ social_links["kazuma"]["description"] = "Będzie dobrze."
                                $ social_links["kazuma"]["background_color"] = "#0a9120"
                                $ social_links["kazuma"]["show_meeting"] = False
                                show social_credits zorder 15 with dissolve
                                $ renpy.pause(2.5)
                                hide social_credits with dissolve

                                kazuma "To do zobaczenia kolego ziomek fam kicia bratku towarzyszu kamracie."

                                luszcz "Baj baj"

                                $ kazuma_wybory = 2
                                $ kazuma_social_link = 3
                        
                        hide kazuma 
                        hide luszcz
                        
                        jump lipowa2
                                                























