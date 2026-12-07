default dzien_lowionko = 0
default noc_lowionko = 0
default ailbib_odebrany = 0
default dinozaur_odebrany = 0
default zlota_odebrany = 0
default fanatyk_odebrany = 0
default vr_odebrany = 0
default spanko_ryby = 0
default czil = 0
default czadzik = 0

image segz = Movie(play="segz.webm", loop=True)

label jezioro:
    label jezioro1:
        if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
            scene bg jezioro3 with fade
        else:
            scene bg jezioro5 with fade
        play music "audio/music/ryby.mp3"

        luszcz "Rybki dzwonią, muszę iść!"

        label jezioro12:
            if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                scene bg jezioro3
            else:
                scene bg jezioro5

            if timer > 1200 and timer < 1800 or timer > 2640 and timer < 3240 or timer > 4080 and timer < 4680 or timer > 5520 and timer < 6120 or timer > 6960 and timer < 7560 or timer > 8400 and timer < 9000 or timer > 9840 and timer < 10440:
                $ spanko_ryby += 1
                if spanko_ryby == 1:
                    $ spanko += 1
                if spanko_ryby == 3:
                    $ spanko += 1
                if spanko_ryby == 5:
                    $ spanko += 1
                if spanko_ryby == 7:
                    $ spanko += 1
                if spanko_ryby == 9:
                    $ spanko += 1
                if spanko_ryby == 11:
                    $ spanko += 1
                if spanko_ryby == 13:
                    $ spanko += 1
                if spanko_ryby == 15:
                    $ spanko += 1
                if spanko_ryby == 17:
                    $ spanko += 1
                if spanko_ryby == 19:
                    $ spanko += 1
                if spanko_ryby == 21:
                    $ spanko += 1
                if spanko_ryby == 23:
                    $ spanko += 1
                if spanko_ryby == 25:
                    $ spanko += 1

                if spanko == 1 and spanko_ryby == 1 and czadzik == 0:
                    $ czadzik = 1
                    play music "audio/music/pole_noc.mp3"
                    luszcz "Robię się troszkę śpiący..."
                else:
                    if spanko == 7 and spanko_ryby > 1 and czil == 0:
                        $ czil = 1
                        luszcz "Jezu jestem mega śpiący..."
                    else:
                        if spanko == 13:
                            luszcz "Nie, nie dam rady"
                            jump spanko2

            menu:
                "{b}Łów (10min){/b}":
                    if fanatyk_odebrany == 1:
                        if timer > 9780 and timer <= 9840:
                            luszcz "Nie zdąże tego zrobić przed Balem"
                            jump jezioro12
                        
                        if timer > 11237 and timer <= 11377:
                            luszcz "Nie zdąże tego zrobić przed Referendum"
                            jump jezioro12
                    else:
                        if timer > 9720 and timer <= 9840:
                            luszcz "Nie zdąże tego zrobić przed Balem"
                            jump jezioro12
                        
                        if timer > 11177 and timer <= 11377:
                            luszcz "Nie zdąże tego zrobić przed Referendum"
                            jump jezioro12
                    play sound "audio/sfx/start.mp3"
                    $ timer += 10
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        $ dzien_lowionko += 1
                        scene bg jezioro2
                    else:
                        $ noc_lowionko += 1
                        $ dzien_lowionko += 1
                        scene bg jezioro4
                    luszcz "…"

                "{b}Wyjdź{/b}":
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        play music "audio/music/pole.mp3"
                    else:
                        play music "audio/music/pole_noc.mp3"
                    jump granica
            
            $ kostka = renpy.random.randint(1, 15)
            if kostka == 1:
                luszcz "Życie by było piękne gdyby janiak zwalił erykowi konia"
            
            if kostka == 2:
                luszcz "Nie czuję … nie czuję mojego suta"
            
            if kostka == 3:
                luszcz "Julian to jest taka hela tylko mamy nad nią kontrole"
            
            if kostka == 4:
                luszcz "Założyłbym cię na wendkę i cię spuścił"
            
            if kostka == 5:
                luszcz "Jeśli miałbym mieć kiedyś body pillow to tylko z Allozaurem"
            
            if kostka == 6:
                luszcz "”to nie wejdzie!” ”to nie wejdzie!” i tak mówiliśmy przez pół godziny"
            
            if kostka == 7:
                luszcz "Margaryna"
            
            if kostka == 8:
                luszcz "Osama bin Laden mnie przeleciał"
            
            if kostka == 9:
                luszcz "Nie kupujcie lemoniady bo to sama woda z cytryną"
            
            if kostka == 10:
                luszcz "Zrobię Brawl Stars w pythonie tylko dodam sex"
            
            if kostka == 11:
                luszcz "Wait jak miał na imię Bartek?"
            
            if kostka == 12:
                luszcz "Umiem wyobrażać sobie ludzi w stroju ziemniaka"
            
            if kostka == 13:
                luszcz "Zawsze bądź sobą. Chyba że możesz być rybakiem."
            
            if kostka == 14:
                luszcz "Obracam wielkimi sumami."
            
            if kostka == 15:
                luszcz "Wszystkie gotki czekają na dobrego rybaka."

            luszcz "…"
            luszcz "…!"

            if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                scene bg jezioro3
            else:
                scene bg jezioro5

            if noc_lowionko == 3 and ailbib_odebrany == 0:
                play sound "audio/sfx/powrot.mp3"
                $ ailbib_odebrany = 1
                show ailbib2 at ryba
                luszcz "O jacie złowroga księga"

                ai "Tak to jestem ja."
                ai "Jak mnie znalazłeś to możesz mnie sobie przywłaszczyć."

                luszcz "Fajnie"

                if biblia == 1:
                    bi "Ej hola hola"
                    bi "A może ja mam coś do powiedzenia?"
                    bi "To jest literalnie anty-ja"
                    bi "Nie bierz jej jest niebezpieczna"

                    ai "Sklej pizde nawet nie wiesz jaka w czeluściach piekła jest stypa"
                    ai "Prosze weź mnie ze sobą może się do czegoś przydam???"

                    luszcz "Biblio, to jest gra wideo, ja bym chciał zebrać w miarę morzliwości wszystkie itemki"

                    bi "Nie ma tak królu złoty"
                    bi "Bóg dał ci wolną wolę ale mi z jakiegoś powodu też."
                    bi "Jak chcesz to bierz tą wiedźmę ale wtedy ja stąd spadam"

                    ai "Ha bardzo dobrze! I tak nikt cię pewnie nawet w połowie nie przeczytał"

                    bi "Ok what ever jakby ciebie też"

                    ai "Dobra spadaj"

                    luszcz "Drogie panie, proszę się nie kłucić."

                    ai "Okej to może wybierz jedną z nas"

                    bi "No"

                    menu:
                        "{b}Wolę Biblię{/b}":
                            bi "Sigma sigma boy sigma boy sigma boy"
                            bi "Dobrze robisz synu"
                            bi "Po dobrej ścieżce wędrujesz"

                            ai "Ok walcie się spadam stąd!!"

                            hide ailbib2
                            play sound "audio/sfx/wolno.mp3"

                            bi "Krótko z nią"
                        
                        "{b}Wolę Ęilbib{/b}":
                            ai "Hel jes"

                            bi "Nie tak nie można..! Do piekła za to pójdziesz!"

                            luszcz "Tam też mam paru ziomkuw do odwiedzenia"

                            bi "Ok ale masz też nieskończone cierpienie"

                            luszcz "Pżyzwyczaję się"

                            ai "Dosłownie nie jest arz tak źle"
                            ai "W piątki grupowo wymyślamy mokre sny dla śmiertelników"

                            bi "To jest dramat"
                            bi "Idę się poskarżyć Bogu!"

                            $ biblia = 0
                            $ ile_item_fabularne -= 1

                            ai "Krótko z nią"

                            $ ailbib = 1
                            $ ile_item_fabularne += 1
                            hide ailbib2
                            play sound "audio/sfx/beta.mp3"
                            "{i}*Ailbib został dodany do ekwipunku*{/i}" 
                else:
                    $ ailbib = 1
                    $ ile_item_fabularne += 1
                    hide ailbib2
                    play sound "audio/sfx/beta.mp3"
                    "{i}*Ailbib został dodany do ekwipunku*{/i}" 
            
                jump jezioro12
       
            if dzien_lowionko >= 3 and dinozaur_odebrany == 0:
                $ dinozaur_odebrany = 1
                play sound "audio/sfx/powrot.mp3"
                if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                    show dinozaur at ryba
                else:
                    show dinozaur2 at ryba

                luszcz "wow jakiś dinożarł"

                d "rawr"

                luszcz "Ja ciebie też"
                luszcz "yay"
                luszcz "Myślę że może mi się do czegoś przydać."

                $ dinozaur = 1
                $ ile_item_fabularne += 1
                hide dinozaur
                hide dinozaur2
                play sound "audio/sfx/beta.mp3"
                "{i}*Dinożarł został dodany do ekwipunku*{/i}" 
                jump jezioro12
            

            if dzien_lowionko >= 7 and vr_odebrany == 0:
                $ vr_odebrany = 1
                play sound "audio/sfx/powrot.mp3"
                if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                    show vr at ryba
                else:
                    show vr2 at ryba

                luszcz "O kurcze to moje gogle vr"
                luszcz "Pewnie siostra chciała je umyć"
                luszcz "Myślę że noszenie ich podczas walki to dobry pomysł"

                $ vr = 1
                $ itemlvl += 4
                hide vr2
                hide v
                play sound "audio/sfx/beta.mp3"
                "{i}*VR Headset został dodany do ekwipunku*{/i}" 
        
                jump jezioro12
            
            label losowanko_jezioro12:
                $ kostka = renpy.random.randint(1, 115)
                if kostka == 1:
                    play sound "audio/sfx/powrot.mp3"
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        show granatr at ryba
                    else:
                        show granatr2 at ryba
                    
                    luszcz "Bombastycznie, granat"

                    if granat == 0:
                        $ ile_item += 1
                    $ granat += 1
                    hide granatr2
                    hide granatr
                    play sound "audio/sfx/beta.mp3"
                    "{i}*Granat został dodany do ekwipunku*{/i}" 

                    jump jezioro12
                
                if kostka == 2:
                    play sound "audio/sfx/powrot.mp3"
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        show bananyr at ryba
                    else:
                        show bananyr2 at ryba
                    
                    luszcz " Uuu uu aa aa iii uu u u"

                    if banany == 0:
                        $ ile_item += 1
                    $ banany += 1
                    hide bananyr2
                    hide bananyr
                    play sound "audio/sfx/beta.mp3"
                    "{i}*Kiść bananów została dodana do ekwipunku*{/i}" 

                    jump jezioro12
                
                if kostka == 3:
                    play sound "audio/sfx/powrot.mp3"
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        show drpepperr at ryba
                    else:
                        show drpepperr2 at ryba
                    
                    luszcz "Intelektualny drink, dla wybranych."

                    if drpepper == 0:
                        $ ile_item += 1
                    $ drpepper += 1
                    hide drpepperr2
                    hide drpepperr
                    play sound "audio/sfx/beta.mp3"
                    "{i}*Dr Pepper został dodany do ekwipunku*{/i}" 

                    jump jezioro12
                
                if kostka == 4:
                    play sound "audio/sfx/powrot.mp3"
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        show royalr at ryba
                    else:
                        show royalr2 at ryba
                    
                    luszcz "Intelektualniejszy dring, dla wybrańszych."

                    if royal == 0:
                        $ ile_item += 1
                    $ royal += 1
                    hide royalr2
                    hide royalr
                    play sound "audio/sfx/beta.mp3"
                    "{i}*Royal Cola została dodana do ekwipunku*{/i}" 

                    jump jezioro12
                
                if kostka >= 5 and kostka <= 6:
                    play sound "audio/sfx/powrot.mp3"
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        show skalkar at ryba
                    else:
                        show skalkar2 at ryba
                    
                    luszcz "Fajnie kamień dzieki"

                    if skalka == 0:
                        $ ile_item += 1
                    $ skalka += 1
                    hide skalkar2
                    hide skalkar
                    play sound "audio/sfx/beta.mp3"
                    "{i}*Ostra Skałka została dodana do ekwipunku*{/i}" 

                    jump jezioro12
                
                if kostka >= 7 and kostka <= 8:
                    play sound "audio/sfx/powrot.mp3"
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        show wodar at ryba
                    else:
                        show wodar2 at ryba
                    
                    luszcz "Wow to woda z kościoła!"

                    if woda == 0:
                        $ ile_item += 1
                    $ woda += 1
                    hide wodar2
                    hide wodar
                    play sound "audio/sfx/beta.mp3"
                    "{i}*Tutorialowa Woda Święcona została dodana do ekwipunku*{/i}" 

                    jump jezioro12
                
                if kostka >= 9 and kostka <= 11:
                    play sound "audio/sfx/powrot.mp3"
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        show jaboler at ryba
                    else:
                        show jaboler2 at ryba
                    
                    luszcz "Łowienie rozwiązuje większość moich problemów, alkohol rozwiązuje resztę."

                    if jabole == 0:
                        $ ile_item += 1
                    $ jabole += 1
                    hide jaboler2
                    hide jaboler
                    play sound "audio/sfx/beta.mp3"
                    "{i}*Jabol został dodany do ekwipunku*{/i}" 

                    jump jezioro12
                
                if kostka >= 12 and kostka <= 14:
                    play sound "audio/sfx/powrot.mp3"
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        show warzywor at ryba
                    else:
                        show warzywor2 at ryba
                    
                    luszcz "Fajnie warzywo dzieki"

                    if warzywo == 0:
                        $ ile_item += 1
                    $ warzywo += 1
                    hide warzywor2
                    hide warzywor
                    play sound "audio/sfx/beta.mp3"
                    "{i}*Warzywo skalne zostało dodane do ekwipunku*{/i}" 

                    jump jezioro12
                
                if kostka >= 15 and kostka <= 24:
                    play sound "audio/sfx/powrot.mp3"
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        show portfelr at ryba
                    else:
                        show portfelr2 at ryba
                    
                    luszcz "Awesome! Thank y"

                    $ money += 1
                    hide portfelr2
                    hide portfelr
                    play sound "audio/sfx/beta.mp3"
                    "{i}*Portfel został dodany do ekwipunku*{/i}" 

                    jump jezioro12
                
                if kostka >= 25 and kostka <= 29:
                    play sound "audio/sfx/powrot.mp3"
                    show segz onlayer overlay at ryba:
                        size (100, 100)          
                    luszcz "!"
                    show segz onlayer overlay at ryba:
                        size (100, 100)
                    luszcz "Ojej panowie pżepraszam"
                    show segz onlayer overlay at ryba:
                        size (100, 100)
                    luszcz "Ja nie chciałem jurz nie przeszkadzam"

                    hide segz
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        scene bg jezioro2
                    else:
                        scene bg jezioro4
                    play sound "audio/sfx/wolno.mp3"
                    
                    "{i}*Łuszcz wypuścił zdobycz do wody*{/i}" 

                    jump jezioro12
                
                if kostka >= 30 and kostka <= 34:
                    play sound "audio/sfx/powrot.mp3"
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        show syryr at ryba
                    else:
                        show syryr2 at ryba

                    luszcz "Chat czy to kultowa gra planszowa Syry Dziadka??"
                    luszcz "Gilgotaj jego syrki…"
                    luszcz "Nie, nie ma na to teraz czasu"

                    hide syryr2
                    hide syryr
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        scene bg jezioro2
                    else:
                        scene bg jezioro4
                    play sound "audio/sfx/wolno.mp3"
                    
                    "{i}*Łuszcz wypuścił zdobycz do wody*{/i}" 

                    jump jezioro12
                
                if kostka >= 35 and kostka <= 39:
                    play sound "audio/sfx/powrot.mp3"
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        show glonojadyr at ryba
                    else:
                        show glonojadyr2 at ryba

                    luszcz "O kurka glonojady"
                    luszcz "Mają około 6-7cm"
                    luszcz "Szkoda że nie mam glonów w domu"
                    luszcz "Bądźcie wolne"

                    hide glonojadyr2
                    hide glonojadyr
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        scene bg jezioro2
                    else:
                        scene bg jezioro4
                    play sound "audio/sfx/wolno.mp3"
                    
                    "{i}*Łuszcz wypuścił zdobycze do wody*{/i}" 

                    jump jezioro12
                
                if kostka >= 40 and kostka <= 44:
                    play sound "audio/sfx/powrot.mp3"
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        show aniolekr at ryba
                    else:
                        show aniolekr2 at ryba

                    ange ":)"
                    luszcz ">:("

                    hide aniolekr2
                    hide aniolekr
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        scene bg jezioro2
                    else:
                        scene bg jezioro4
                    play sound "audio/sfx/wolno.mp3"
                    
                    "{i}*Łuszcz wypuścił zdobycz do wody*{/i}" 

                    jump jezioro12
                
                if kostka >= 45 and kostka <= 49:
                    play sound "audio/sfx/powrot.mp3"
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        show homarr at ryba
                    else:
                        show homarr2 at ryba

                    nieb "Niebieski chomar twoja opinia jest inwalidą"

                    hide homarr2
                    hide homarr
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        scene bg jezioro2
                    else:
                        scene bg jezioro4
                    play sound "audio/sfx/wolno.mp3"
                    
                    "{i}*Łuszcz wypuścił zdobycz do wody*{/i}" 

                    jump jezioro12
                
                if kostka >= 50 and kostka <= 54:
                    play sound "audio/sfx/powrot.mp3"
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        show hytelr at ryba
                    else:
                        show hytelr2 at ryba

                    luszcz "Chat patrzcie to Hytale!!"
                    luszcz "Kupcie sobie hytale chat"
                    luszcz "czy coś"
                    luszcz "Ale ja nie potrzebuje mam jurz na steamie"

                    hide hytelr2
                    hide hytelr
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        scene bg jezioro2
                    else:
                        scene bg jezioro4
                    play sound "audio/sfx/wolno.mp3"
                    
                    "{i}*Łuszcz wypuścił zdobycz do wody*{/i}" 

                    jump jezioro12
                
                if kostka >= 55 and kostka <= 61:
                    play sound "audio/sfx/powrot.mp3"
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        show rybar at ryba
                    else:
                        show rybar2 at ryba

                    luszcz "Po co mi to badziewie"
                    luszcz "Ryba do wora wur do jeziora"

                    hide rybar2
                    hide rybar
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        scene bg jezioro2
                    else:
                        scene bg jezioro4
                    play sound "audio/sfx/wolno.mp3"
                    
                    "{i}*Łuszcz wypuścił zdobycz do wody*{/i}" 

                    jump jezioro12
                
                if kostka >= 62 and kostka <= 67:
                    play sound "audio/sfx/powrot.mp3"
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        show durr at ryba
                    else:
                        show durr2 at ryba

                    luszcz "O boerz ale potwór"
                    luszcz "Nie potrzebuje cie w naszym składzie"

                    hide durr2
                    hide durr
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        scene bg jezioro2
                    else:
                        scene bg jezioro4
                    play sound "audio/sfx/wolno.mp3"
                    
                    "{i}*Łuszcz wypuścił zdobycz do wody*{/i}" 

                    jump jezioro12
                
                if kostka >= 68 and kostka <= 72:
                    play sound "audio/sfx/powrot.mp3"
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        show grunmagr at ryba
                    else:
                        show grunmagr2 at ryba

                    grun "pomóż mi kurwa…"
                    luszcz "nie"

                    hide grunmagr2
                    hide grunmagr
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        scene bg jezioro2
                    else:
                        scene bg jezioro4
                    play sound "audio/sfx/wolno.mp3"
                    
                    "{i}*Łuszcz wypuścił zdobycz do wody*{/i}" 

                    jump jezioro12
                
                if kostka >= 73 and kostka <= 80 and fanatyk_odebrany == 0:
                    if timer > 9730 and timer <= 9840:
                        jump losowanko_jezioro12
                    if timer > 11287 and timer <= 11377:
                        jump losowanko_jezioro12
                    if timer >= 540 and timer <= 1140 or timer >= 1980 and timer <= 2580 or timer >= 3420 and timer <= 4020 or timer >= 4860 and timer <= 5460 or timer >= 6300 and timer <= 6900 or timer >= 7740 and timer <= 8340 or timer >= 9180 and timer <= 9780 or timer >= 10620 and timer <= 11220:
                        $ fanatyk_odebrany = 1
                        play sound "audio/sfx/powrot.mp3"
                        if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                            show karasr at ryba
                        else:
                            show karasr2 at ryba

                        luszcz "O boże karaś fujj"
                        luszcz "Ale od niego wali"
                        luszcz "Nienawidze karasi"
                        luszcz "Po hója one jedzą to gówno…"

                        show fanatyk neutral at right
                        with vpunch

                        fanatyk "KARASIE JEDZĄ GÓWNO?!"
                        fanatyk "sam jesteś gównojadem!"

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

                        jump fight181
                
                if kostka >= 81 and kostka <= 115 and zlota_odebrany == 0 and vr_odebrany == 1:
                    $ zlota_odebrany = 1
                    play sound "audio/sfx/powrot.mp3"
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        show zlotar at ryba
                    else:
                        show zlotar2 at ryba

                    if ailbib_odebrany == 1:
                        luszcz "O kurcze złota rybka"

                        zlota "Hejka jak coś to złowiłeś wszystkie przydatne do progressu itemki"
                        zlota "Teraz tylko zostały te co leczą i atakują i jakiś random szit"
                        zlota "Tak tylko chciałam powiedzieć"
                        zlota "Siema"
                    else:
                        luszcz "O kurcze złota rybka"

                        zlota "Hejka jak coś to złowiłeś póki co prawie wszystkie przydatne do progressu itemki"
                        zlota "Został tylko jeden ale żeby go wyłowić byś raczej potrzebował podpowiedzi"
                        zlota "Więc na razie może się tym nie męcz"
                        zlota "Tak tylko chciałam powiedzieć"
                        zlota "Siema"

                    hide zlotar2
                    hide zlotar
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        scene bg jezioro2
                    else:
                        scene bg jezioro4
                    play sound "audio/sfx/wolno.mp3"
                    
                    "{i}*Złota rybka wróciła do wody*{/i}" 

                    jump jezioro12

                jump losowanko_jezioro12

    label after_fight181:
        play music "audio/music/ryby.mp3"
        if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
            scene bg jezioro2
        else:
            scene bg jezioro4

        if fight181_przegranko < 12:
            $ teamlvl = teamlvl + 120 - 10*fight181_przegranko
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

        $ fight181_przegranko = 0
        $ money += 2
        "{i}*do ekwipunku zostały dodane 2 portfele*{/i}"

        luszcz "Okay big guy"

        jump jezioro12