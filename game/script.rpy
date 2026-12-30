default choice_position = 405

init python:
    def get_time(timer):
        day = timer // 1440 + 1
        hour = (timer % 1440) // 60
        minute = timer % 60
        return day, hour, minute

define gui.text_font = "DejaVuSans.ttf"
image w = "images/emotki/w.png"
image a = "images/emotki/a.png"
image s = "images/emotki/s.png"
image d = "images/emotki/d.png"
image wa = "images/emotki/wa.png"
image wd = "images/emotki/wd.png"
image sa = "images/emotki/sa.png"
image sd = "images/emotki/sd.png"

image w = im.Scale("images/emotki/w.png", 36, 36)
image a = im.Scale("images/emotki/a.png", 36, 36)
image s = im.Scale("images/emotki/s.png", 36, 36)
image d = im.Scale("images/emotki/d.png", 36, 36)
image wa = im.Scale("images/emotki/wa.png", 36, 36)
image wd = im.Scale("images/emotki/wd.png", 36, 36)
image sa = im.Scale("images/emotki/sa.png", 36, 36)
image sd = im.Scale("images/emotki/sd.png", 36, 36)

default ado = 0
default kostka = 0
default kostka2 = 0
default timer = 537
default money = 3

label postacie:
    define erykd = Character("Eryk", color="#7e2020")
    define teofil = Character("Teofil", color="#5a1285")
    define mateusz = Character("Mateusz", color="#121f97")

    define all = Character("Wszyscy", color="#6a6a6e")
    define random1 = Character("Random", color="#4e4e8a")
    define nikt = Character("???", color="#6a6a6e")

    define luszcz1 = Character("Jaciem Czułsz", color="#1d0cbb")
    define luszcz4 = Character("Ziemniak", color="#1d0cbb")
    define luszcz3 = Character("Pokojówka Kunegunda", color="#1d0cbb")

    define luszcz = Character("Łuszcz", color="#1d0cbb")
    image luszcz siedzi right = Transform("luszcz siedzi", xzoom=-1) 
    image luszcz zmentzony right = Transform("luszcz zmentzony", xzoom=-1) 
    image luszcz neutral right = Transform("luszcz neutral", xzoom=-1) 
    image luszcz sigma right = Transform("luszcz sigma", xzoom=-1) 
    image luszcz wtf right = Transform("luszcz wtf", xzoom=-1) 
    image luszcz blush right = Transform("luszcz blush", xzoom=-1) 
    image luszcz piernik right = Transform("luszcz piernik", xzoom=-1) 
    image luszcz ciasto right = Transform("luszcz ciasto", xzoom=-1) 
    image luszcz nuz right = Transform("luszcz nuz", xzoom=-1) 
    image luszcz bal right = Transform("luszcz bal", xzoom=-1) 
    
    image toxic_pea neutral right = Transform("toxic_pea neutral", xzoom=-1)

    define rizzler = Character("Głos Rizzlera", color="#6357cf")
    define dentysta = Character("Głos Dentysty", color="#9691c9")
    define stomatolog = Character("Głos Stomatologa", color="#3b328a")

    define owca = Character("Owca", color="#382a17")

    image lilith neutral1 right = Transform("lilith neutral1", xzoom=-1) 
    image lilith neutral2 right = Transform("lilith neutral2", xzoom=-1) 
    image lilith neutral3 right = Transform("lilith neutral3", xzoom=-1) 
    image lilith neutral4 right = Transform("lilith neutral4", xzoom=-1) 
    image lilith neutral5 right = Transform("lilith neutral5", xzoom=-1) 

    define patykarz = Character("Przywódca Patykarzy", color="#f5b75b")
    define gobliny = Character("Gobliny", color="#521414")
    define wargowie = Character("Wargowie", color="#882345")
    define krasnoludy = Character("Krasnoludy", color="#49237a")
    define elfy = Character("Elfy", color="#386414")
    define ludzie = Character("Ludzie", color="#64481f")

    define piekarnik = Character("Piekarnik", color="#252541")
    define piekarnik2 = Character("?Wehikuł Czasu?", color="#252541")

    define salmonella = Character("Salmonella", color="#926CAA")

    define bezimienny = Character("Bezimienny", color="#11663e")
    
    define janiak = Character("Maciej Janiak", color="#ffe658")

    define mleczarz = Character("Mleczarz", color="#807e7c")

    define sw = Character("Skalny Wędrowiec", color="#68625c")

    define allozaur = Character("Allozaur", color="#0f3955")

    define placeholder = Character("Placeholder", color="#272727")

    define cichociemny = Character("Cichociemny", color="#345a74")

    define stasiuk = Character("Stasiuk", color="#6d2477")

    define platon = Character("Platon", color="#5dafe6")

    define marian = Character("Marian", color="#3700ff")
    define michal = Character("Michałek", color="#8a117a")
    define ola = Character("Ola", color="#f80088")
    image marian neutral right = Transform("marian neutral", xzoom=-1) 
    image michal neutral right = Transform("michal neutral", xzoom=-1) 
    image ola neutral right = Transform("ola neutral", xzoom=-1) 

    define tasma = Character("Taśma", color="#919191")
    image tasma neutral right = Transform("tasma neutral", xzoom=-1) 
    image tasma tasma right = Transform("tasma tasma", xzoom=-1) 
    define sex = Character("Sex tasiemka", color="#cccccc")

    define czarodziej = Character("Czarodziej", color="#222222")
    image czarodziej neutral right = Transform("czarodziej neutral", xzoom=-1) 
    image czarodziej neutral2 right = Transform("czarodziej neutral2", xzoom=-1) 

    define rand = Character("Ktoś z widowni", color="#8a8a8a")

    define pies = Character("Raphtalia", color="#d87829")

    define golem = Character("Golem", color="#858281")

    define gwiazda = Character("Gwiazda Śmierci", color="#3b3b3b")

    define drukarka = Character("Drukarka 3D", color="#1a188b")

    define duda = Character("Andrzej Duda", color="#a17c5c")
    image duda neutral right = Transform("duda neutral", xzoom=-1) 

    define eminem = Character("Shadow", color="#32313a")
    define cid = Character("Cid", color="#32313a")
    image eminem sad right = Transform("eminem sad", xzoom=-1) 
    image eminem neutral reka right = Transform("eminem neutral reka", xzoom=-1) 
    image eminem neutral right = Transform("eminem neutral", xzoom=-1) 

    define urban = Character("Jerzy Urban", color="#ff4040")
    define urban_zly = Character("Jerzy Urban", color="#ff4040")
    image urban neutral right = Transform("urban neutral", xzoom=-1)

    define zyd = Character("Żyd", color="#25ff37")
    image zyd neutral right = Transform("zyd neutral", xzoom=-1) 
    image zyd lampa right = Transform("zyd lampa", xzoom=-1) 

    define kazuma = Character("Kazuma", color="#dbf01f")
    image kazuma neutral right = Transform("kazuma neutral", xzoom=-1) 
    image kazuma czapka right = Transform("kazuma czapka", xzoom=-1) 
    image kazuma strzal right = Transform("kazuma strzal", xzoom=-1) 

    define tarczownik = Character("Naofumi", color="#0a570a")
    image tarczownik neutral right = Transform("tarczownik neutral", xzoom=-1) 

    define emina = Character("Eminem", color="#a2a571")
    
    define burmistrz = Character("Burmistrz", color="#f8bf44")
    image burmistrz neutral right = Transform("burmistrz neutral", xzoom=-1) 

    define papaj = Character("Jan Paweł II", color="#575719")
    image papaj right = Transform("papaj", xzoom=-1) 

    define gargantuar2 = Character("Gargantuar 2", color="#08993f")
    define gargantuar1 = Character("Gargantuar 1", color="#08993f")

    define duchs = Character("Duch Święty", color="#fffbc0")

    define tanya = Character("Tanya", color="#034713")
    image tanya neutral right = Transform("tanya neutral", xzoom=-1) 

    define lb = Character("Łuszcz i Burmistrz", color="#9e9e9e")

    define braun = Character("Grzegorz Braun", color="#4d2d0d")
    image braun neutral right = Transform("braun neutral", xzoom=-1) 
    image braun shock right = Transform("braun schock", xzoom=-1) 
    image braun smile right = Transform("braun smile", xzoom=-1) 

    define ksiadz = Character("Ksiądz", color="#8607b8")

    define siostra = Character("Marysia", color="#5c2672")

    define subaru = Character("Natsuki Subaru", color="#ce8d15")
    image subaru neutral right = Transform("subaru neutral", xzoom=-1) 
    image subaru krzyk right = Transform("subaru krzyk", xzoom=-1) 
    image subaru krzyk2 right = Transform("subaru krzyk2", xzoom=-1) 

    define kult = Character("Kultysci", color="#3b3d3a")

    define diddy = Character("Diddy", color="#41301e")

    define faris = Character("Faris NyanNyan", color="#DFA09A")
    image faris neutral right = Transform("faris neutral", xzoom=-1) 

    define tentacle = Character("Hentai Tentakle potwór", color="#db5555")

    define toxic = Character("Toxic Pea", color="#7ec753")

    define nemeczek = Character("Nemeczek", color="#49290b")

    define grzes = Character("Grześ", color="#49290b")
    image grzesiu neutral right = Transform("grzesiu neutral", xzoom=-1) 

    define gotka = Character("Takemi", color="#090457")
    image gotka neutral right = Transform("gotka neutral", xzoom=-1) 

    define kosc = Character("Kościelny", color="#9db2f8")
    image kosc neutral left = Transform("kosc neutral", xzoom=-1) 
    image kosc zly left = Transform("kosc zly", xzoom=-1)

    define czarny = Character("Czarny", color="#3a3a3b")

    image patrasche neutral right = Transform("patrasche neutral", xzoom=-1) 
    image patrasche neutral2 right = Transform("patrasche neutral2", xzoom=-1) 

    define rem = Character("Rem", color="#91C0F9")
    define ram = Character("Ram", color="#FFA7BA")
    image ram neutral right = Transform("ram neutral", xzoom=-1) 
    image rem neutral right = Transform("rem neutral", xzoom=-1) 

    define akane = Character("Akane", color="#0a02eb")
    define shinobu = Character("Shinobu", color="#f7d954")
    image shinobu neutral right = Transform("shinobu neutral", xzoom=-1) 

    define eryk = Character("Eryk", color="#7e0a0a")
    image eryk neutral right = Transform("eryk neutral", xzoom=-1) 

    define kibol1 = Character("Kibol 1", color="#ffffff")
    define kibol2 = Character("Kibol 2", color="#ffffff")

    define gnom = Character("Noggin Gnomes", color="#180a9b")

    define lilith = Character("Lilith", color="#AA5769")

    define turek = Character("Turek", color="#910909")
    define turek2 = Character("Brat Turka", color="#c70d0d")
    image turek neutral right = Transform("turek neutral", xzoom=-1) 

    define ares = Character("Ares", color="#910909")

    define zul = Character("Żul", color="#664b22")

    define rydz_ryzyk = Character("Rydz-Ryzyk", color="#801b1b")

    define arteuszek = Character("Arteuszek", color="#776767")

    define prymon = Character("Pan Prymon", color="#e95e54")

    define obama = Character("Barack Obama", color="#362415")

    define kononowicz = Character("Kononowicz", color="#12db7d")

    define mclowicz = Character("Mcłowicz", color="#87c932")

    define jaruzel = Character("Jaruzel", color="#5c0701")

    define girek = Character("Girek", color="#570303")

    define babcia = Character("Babcia", color="#574b4b")

    define dzieciak = Character("Jakis dzieciak", color="#8bcf4b8e")

    define stefan = Character("Stefan", color="#d8ca07")

    define daj = Character("Daj", color="#e258588e")

    define krystian = Character("Krystian", color="#ff20208e")

    define piotrek = Character("Piotrek", color="#ffffff")

    define kip = Character("Krystian i Piotrek", color="#ce6a6a")

    define harambe = Character("Harambe", color="#583c2f")

    define trump = Character("Donald Trump", color="#c47214")

    define musial = Character("Maciej Musiał", color="#bdbdbd")

    define cybertruck3 = Character("Cybertruck", color="#ffffff")

    define tata = Character("Tata", color="#474444")

    define yusuke = Character("Yusuke", color="#436ee6")
    image yusuke neutral right = Transform("yusuke neutral", xzoom=-1) 

    image mk neutral right = Transform("mk neutral", xzoom=-1) 

    define cien = Character("Ostry Cień Mgły", color="#686868")

    define nu = Character("Nu", color="#8b520b")

    define gamma = Character("Gamma", color="#50577c")
    image gamma neutral right = Transform("gamma neutral", xzoom=-1) 

    define obi = Character("Obi-Wan Kenobi", color="#9b6c46")

    define luigi = Character("Luigi", color="#2be92b")
    image luigi neutral right = Transform("luigi neutral", xzoom=-1) 

    define maduro = Character("Nicolás Maduro", color="#c47214")
    image maduro neutral right = Transform("maduro neutral", xzoom=-1) 

    define nawrocki = Character("Karol Nawrocki", color="#e01b1b")

    define tusk = Character("Donald Tusk", color="#3a4df0")

    define n = Character("Narrator", color="#cccccc")

    define luszcz2 = Character("Maciej_Rel", color="#1d0cbb")

    define adolf = Character("Adolf Hitler", color="#444444")

    define sunflower = Character("Sunflower", color="#D59F1F")

    define grucha = Character("Grucha", color="#507E03")

    define grzyb = Character("Grzyb", color="#3C1B6D")

    define chomper = Character("Chomper", color="#1d0cbb")

    define ai = Character("Ailbib", color="#2b2a2a")

    define bi = Character("Biblia", color="#ffffff")

    define d = Character("Dinozaur", color="#15d344")

    define ange = Character("Aniołek", color="#ffffff")

    define nieb = Character("Niebieski Homar", color="#2743e0")

    define grun = Character("Grün Mag", color="#0d5f1a")

    define fanatyk = Character("Fanatyk Wędkarstwa", color="#7c6c24")

    define zlota = Character("Złota Rybka", color="#c5a722")

    define us = Character("Urzędniczki Skarbowe", color="#b6ab79")

    define saul = Character("Saul Goodman", color="#8baf29")

    define kasyn = Character("Kasyniarz", color="#e43636")

    define policja1 = Character("Urzędniczka Skarbowa 1", color="#1325ca")

    define policja2 = Character("Urzędniczka Skarbowa 2", color="#1325ca")

    define dzieci = Character("Dzieci", color="#8baf29")

    define dziecko = Character("Dziecko", color="#f18b38")

    define chlopiec = Character("Chłopiec", color="#f72f2f")

    define tvp = Character("TVP", color="#ffffff")

    define tvn = Character("TVN", color="#1815d8")

    define republika = Character("Republika", color="#f72f2f")

    define polsat = Character("Polsat", color="#e9d41d")

    define blobber = Character("Blobber", color="#502816")

    define gkp = Character("Głupi Królik Pies", color="#e4d97a")
     
    define glos = Character("Głos", color="#497516")

    define glosy = Character("Wiele głosów", color="#8c8d8a")

    define pingwin = Character("Pingwin z aparatem", color="#a2a79d")

    define vergil = Character("Vergil", color="#430e80")

    define bartuch = Character("Bartuch Przeździuch", color="#693e1b")

    define epsilon = Character("Epsilon", color="#BEE0E0")

    define delta = Character("Delta", color="#A8A4BE")

    define mosad = Character("Agenci Mosadu", color="#2e10d8")

    define lunikt = Character("Łuszcz i ???", color="#1a547a")

    define lujezus = Character("Łuszcz i Jezus", color="#1a547a")

    define jezus = Character("Jezus", color="#2c9e3b")
    
    define lechv = Character("Lech V", color="#cfbb45")

    define lechvi = Character("Lech VI", color="#6a8f13")

    define llechvi = Character("Łuszcz i Lech VI", color="#249cb1")

    define kunegunda = Character("Kunegunda", color="#9315ac")

    define legionista1 = Character("Legionista 1", color="#d62d2d")
    define legionista2 = Character("Legionista 2", color="#d37924")

    define beria = Character("Ławrientij Beria", color="#dd12e4")

    define chruszczow = Character("Nikita Chruszczow", color="#d855a6")

    define malenkov = Character("Gieorgij Malenkow", color="#9c3ee9")

    define goblin = Character("Goblin", color="#5e0101")

    define stalin = Character("Józef Stalin", color="#fa0000")
    image stalin duch right = Transform("stalin duch", xzoom=-1) 

    define mac = Character("Maciek Maciak", color="#ff0000")
    define kalach = Character("Kałach", color="#4d0e0e")
    define putin = Character("Władimir Władimirowicz Putin", color="#084b2f")

    define bilbo = Character("Bilbo", color="#473b28")
    image bilbo neutral right = Transform("bilbo neutral", xzoom=-1)

    image tusk neutral right = Transform("tusk neutral", xzoom=-1)
    image nawrocki neutral right = Transform("nawrocki neutral", xzoom=-1)


    define ailbo = Character("Ailbo", color="#b67f27")

    define dilbo = Character("Dilbo", color="#105e1a")
    image dilbo neutral right = Transform("dilbo neutral", xzoom=-1) 
    image dilbo happy right = Transform("dilbo happy", xzoom=-1) 
    image dilbo zly right = Transform("dilbo zly", xzoom=-1) 

    define elrondo = Character("Elrondo", color="#6f8173")

label pozycje:
    transform haczyki:
        xalign 0.79
        yalign 0.74

    transform ryba:
        xalign 0.53
        yalign 0.49
    transform granatz:
        xalign 0.83
        yalign 0.50


    label vr:
        transform gorasojusznik1:
            xalign 0.32
            yalign 0.09

        transform dolsojusznik1:
            xalign 0.32
            yalign 0.22

        transform gorasojusznik2:
            xalign 0.32
            yalign 0.64

        transform dolsojusznik2:
            xalign 0.32
            yalign 0.78

        transform gorasojusznik3:
            xalign 0.18
            yalign 0.37

        transform dolsojusznik3:
            xalign 0.18
            yalign 0.50

        transform rzygi_sojusznik1:
            xalign 0.27
            yalign 0.16

        transform rzygi_sojusznik2:
            xalign 0.27
            yalign 0.83

        transform rzygi_sojusznik3:
            xalign 0.115
            yalign 0.50
        
        transform rzygi_wrog3:
            xalign 0.885
            yalign 0.51
            


    label pozycje_wojownikow:
        transform slightleft:
            xalign 0.25
            yalign 1.0
        
        transform slightleft2:
            xalign 0.15
            yalign 1.0
        
        transform slightright:
            xalign 0.75
            yalign 1.0
        
        transform slightright2:
            xalign 0.85
            yalign 1.0

        transform time:
            xalign 0.97
            yalign 0.03

        transform sojusznik1:
            xalign 0.20
            yalign 0.10
        
        transform sojusznik1p:
            xalign 0.03
            yalign 0.08

        transform sojusznik2:
            xalign 0.20
            yalign 0.90

        transform sojusznik3:
            xalign 0.05
            yalign 0.50

        transform wrog1:
            xalign 0.80
            yalign 0.10
        
        transform wrog12:
            xalign 0.78
            yalign 0.03
        
        transform wrog22:
            xalign 0.78
            yalign 0.90

        transform wrog2:
            xalign 0.80
            yalign 0.90
        
        transform wrog32:
            xalign 0.60
            yalign 0.50

        transform wrog3:
            xalign 0.95
            yalign 0.50

    label pozycje_center:
        transform center_sojusznik1:
            xalign 0.22
            yalign 0.18

        transform center_sojusznik2:
            xalign 0.22
            yalign 0.75

        transform center_sojusznik3:
            xalign 0.085
            yalign 0.47

        transform center_sojusznik1r:
            xalign 0.235
            yalign 0.18

        transform center_sojusznik2r:
            xalign 0.235
            yalign 0.75

        transform center_sojusznik3r:
            xalign 0.1
            yalign 0.47

        transform center_wrog1:
            xalign 0.78
            yalign 0.18

        transform center_wrog2:
            xalign 0.78
            yalign 0.75

        transform center_wrog3:
            xalign 0.915
            yalign 0.47

    label pozycje_prison:
        transform prison_sojusznik1:
            xalign 0.165
            yalign 0.075

        transform prison_sojusznik2:
            xalign 0.165
            yalign 0.925

        transform prison_sojusznik3:
            xalign 0
            yalign 0.50

        transform prison_wrog1:
            xalign 0.835
            yalign 0.075

        transform prison_wrog2:
            xalign 0.835
            yalign 0.925

        transform prison_wrog3:
            xalign 100
            yalign 0.50

    label pozycje_head:
        transform head_sojusznik1:
            xalign 0.228
            yalign 0.10

        transform head_sojusznik2:
            xalign 0.228
            yalign 0.66

        transform head_sojusznik3:
            xalign 0.09
            yalign 0.38

        transform head_wrog1:
            xalign 0.772
            yalign 0.075

        transform head_wrog2:
            xalign 0.772
            yalign 0.63

        transform head_wrog3:
            xalign 0.91
            yalign 0.35
        
        transform head_sojusznik11:
            xalign 0.228
            yalign 0.075

        transform head_sojusznik21:
            xalign 0.228
            yalign 0.63

        transform head_sojusznik31:
            xalign 0.09
            yalign 0.35

        transform head_wrog11:
            xalign 0.228
            yalign 0.10

        transform head_wrog21:
            xalign 0.772
            yalign 0.66

        transform head_wrog31:
            xalign 0.91
            yalign 0.38

    label pozycje_nadhead:
        transform nadhead_sojusznik1:
            xalign 0.228
            yalign 0.005

        transform nadhead_sojusznik2:
            xalign 0.228
            yalign 0.54

        transform nadhead_sojusznik3:
            xalign 0.09
            yalign 0.28

        transform nadhead_wrog1:
            xalign 0.772
            yalign 0.005

        transform nadhead_wrog2:
            xalign 0.772
            yalign 0.54

        transform nadhead_wrog3:
            xalign 0.91
            yalign 0.28

    label pozycje_bok:
        transform bok_sojusznik1:
            xalign 0.19
            yalign 0.24

        transform bok_sojusznik2:
            xalign 0.19
            yalign 0.80

        transform bok_sojusznik3:
            xalign 0.057
            yalign 0.51

        transform bok_wrog1:
            xalign 0.81
            yalign 0.24

        transform bok_wrog2:
            xalign 0.81
            yalign 0.80

        transform bok_wrog3:
            xalign 0.943
            yalign 0.51
    
    label pozycje_weapon:
        transform weapon_sojusznik1:
            xalign 0.265
            yalign 0.18

        transform weapon_sojusznik2:
            xalign 0.265
            yalign 0.73

        transform weapon_sojusznik3:
            xalign 0.13
            yalign 0.45

        transform weapon_wrog1:
            xalign 0.735
            yalign 0.18

        transform weapon_wrog2:
            xalign 0.735
            yalign 0.73

        transform weapon_wrog3:
            xalign 0.87
            yalign 0.45
        
        transform weapon_wrog1z:
            xalign 0.71
            yalign 0.27

        transform weapon_wrog2z:
            xalign 0.74
            yalign 0.825

        transform weapon_wrog3z:
            xalign 0.85
            yalign 0.53
    
    label pozycje_tarcza:
        transform tarcza_sojusznik1:
            xalign 0.365
            yalign 0.18

        transform tarcza_sojusznik2:
            xalign 0.365
            yalign 0.82

        transform tarcza_sojusznik3:
            xalign 0.365
            yalign 0.50

        transform tarcza_wrog1:
            xalign 0.635
            yalign 0.18

        transform tarcza_wrog2:
            xalign 0.635
            yalign 0.82

        transform tarcza_wrog3:
            xalign 0.635
            yalign 0.50

    label pozycje_tla:
        transform tlo_sojusznik1:
            xalign 0.193
            yalign 0.075

        transform tlo_sojusznik2:
            xalign 0.193
            yalign 0.925

        transform tlo_sojusznik3:
            xalign 0.04
            yalign 0.50

        transform tlo_wrog1:
            xalign 0.807
            yalign 0.075

        transform tlo_wrog2:
            xalign 0.807
            yalign 0.925

        transform tlo_wrog3:
            xalign 0.96
            yalign 0.50


label fight_stats:
    default dialog_fight1 = 0
    default dialog_fight2 = 0
    default dialog_fight3 = 0

    default liczba_sojusznikow = 1
    default ile_sojusznikow = 0
    default ile_wrogow = 0

    default luszcz_sex = 0
    default eminem_sex = 0
    default urban_sex = 0
    default zyd_sex = 0
    default kazuma_sex = 0
    default tarczownik_sex = 0

    default luszcz_weapon = 1
    default eminem_weapon = 0
    default urban_weapon = 1
    default zyd_weapon = 1
    default kazuma_weapon = 1
    default tarczownik_weapon = 1

    default luszcz_fighter = 0
    default eminem_fighter = 0
    default urban_fighter = 0
    default zyd_fighter = 0
    default kazuma_fighter = 0
    default tarczownik_fighter = 0

    default luszcz_sojusznik = 1
    default eminem_sojusznik = 0
    default urban_sojusznik = 0
    default zyd_sojusznik = 0
    default kazuma_sojusznik = 0
    default tarczownik_sojusznik = 0

    default luszcz_wybrany = 0
    default eminem_wybrany = 0
    default urban_wybrany = 0
    default zyd_wybrany = 0
    default kazuma_wybrany = 0
    default tarczownik_wybrany = 0

    default luszcz_obrona = 0
    default eminem_obrona = 0
    default urban_obrona = 0
    default zyd_obrona = 0
    default kazuma_obrona = 0
    default tarczownik_obrona = 0

    default luszcz_hp = 25
    default eminem_hp = 20
    default urban_hp = 25
    default zyd_hp = 15
    default kazuma_hp = 15
    default tarczownik_hp = 20

    default luszcz_sp = 50
    default eminem_sp = 40
    default urban_sp = 50
    default zyd_sp = 30
    default kazuma_sp = 30
    default tarczownik_sp = 40

    default luszcz_sp_now = luszcz_sp
    default eminem_sp_now = eminem_sp
    default urban_sp_now = urban_sp
    default zyd_sp_now = zyd_sp
    default kazuma_sp_now = kazuma_sp
    default tarczownik_sp_now = tarczownik_sp

    default luszcz_hp_now = luszcz_hp
    default eminem_hp_now = eminem_hp
    default urban_hp_now = urban_hp
    default zyd_hp_now = zyd_hp
    default kazuma_hp_now = kazuma_hp
    default tarczownik_hp_now = tarczownik_hp

    default luszcz_min_attack = 1
    default eminem_min_attack = 2
    default urban_min_attack = 0
    default zyd_min_attack = 1
    default kazuma_min_attack = 0
    default tarczownik_min_attack = 1

    default luszcz_max_attack = 4
    default eminem_max_attack = 5
    default urban_max_attack = 4
    default zyd_max_attack = 5
    default kazuma_max_attack = 8
    default tarczownik_max_attack = 5

    default luszcz_max_attack_now = luszcz_max_attack
    default eminem_max_attack_now = eminem_max_attack
    default urban_max_attack_now = urban_max_attack
    default zyd_max_attack_now = zyd_max_attack
    default kazuma_max_attack_now = kazuma_max_attack
    default tarczownik_max_attack_now = tarczownik_max_attack

    default luszcz_min_attack_now = luszcz_min_attack
    default eminem_min_attack_now = eminem_min_attack
    default urban_min_attack_now = urban_min_attack
    default zyd_min_attack_now = zyd_min_attack
    default kazuma_min_attack_now = kazuma_min_attack
    default tarczownik_min_attack_now = tarczownik_min_attack

    default luszcz_max_attack_now_true = luszcz_max_attack
    default eminem_max_attack_now_true = eminem_max_attack
    default urban_max_attack_now_true = urban_max_attack
    default zyd_max_attack_now_true = zyd_max_attack
    default kazuma_max_attack_now_true = kazuma_max_attack
    default tarczownik_max_attack_now_true = tarczownik_max_attack

    default luszcz_min_attack_now_true = luszcz_min_attack
    default eminem_min_attack_now_true = eminem_min_attack
    default urban_min_attack_now_true = urban_min_attack
    default zyd_min_attack_now_true = zyd_min_attack
    default kazuma_min_attack_now_true = kazuma_min_attack
    default tarczownik_min_attack_now_true = tarczownik_min_attack

    default luszcz_attack = 0
    default eminem_attack = 0
    default urban_attack = 0
    default zyd_attack = 0
    default kazuma_attack = 0
    default tarczownik_attack = 0

    default pager_boom = 0

    default luszcz_piguly = 0
    default eminem_piguly = 0
    default urban_piguly = 0
    default zyd_piguly = 0
    default kazuma_piguly = 0

    default luszcz_lagodny = 0
    default eminem_lagodny = 0
    default urban_lagodny = 0
    default zyd_lagodny = 0
    default kazuma_lagodny = 0
    default tarczownik_lagodny = 0

    default luszcz_drpepper = 0
    default eminem_drpepper = 0
    default urban_drpepper = 0
    default zyd_drpepper = 0
    default kazuma_drpepper = 0
    default tarczownik_drpepper = 0

    default luszcz_zloty_czlowiek = 0
    default eminem_zloty_czlowiek = 0
    default urban_zloty_czlowiek = 0
    default zyd_zloty_czlowiek = 0
    default kazuma_zloty_czlowiek = 0
    default tarczownik_zloty_czlowiek = 0

    default luszcz_stun = 0
    default eminem_stun = 0
    default urban_stun = 0
    default zyd_stun = 0
    default kazuma_stun = 0
    default tarczownik_stun = 0


label prolog_decyzje:
    default gotka_poznanie = 0
    default ofiara = 0

# 0 - NIE BO NIE ZNA, 1 - 50/50, 2 - ZAGŁOSUJE NA TAK, 10 - ZAGŁOSUJE NA NIE, 100 - NIE ŻYJE
label wybory:
    default allozaur_wybory = 0
    default eminem_wybory = 0
    default zyd_wybory = 0
    default braun_wybory = 0
    default burmistrz_wybory = 0
    default nemeczek_wybory = 100
    default toxic_pea_wybory = 0
    default tarczownik_wybory = 0
    default urban_wybory = 0
    default silver_sextape_wybory = 0
    default babcia_wybory = 0
    default krystian_wybory = 0
    default piotrek_wybory = 0
    default kosc_wybory = 100
    default trump_wybory = 0
    default gotka_wybory = 0
    default kazuma_wybory = 0
    default duda_wybory = 0
    default yusuke_wybory = 0
    default bilbo_wybory = 0
    default dilbo_wybory = 0
    default tesla_wybory = 0
    default mleczarz_wybory = 0
    default tata_wybory = 2

# 0 - NIE ZNA, 1-9 - SOCIAL LINK, 10 - ZŁE ZAKOŃCZENIE, 100 - DEAD END

label social_links:
    default zyd_social_link = 0
    default burmistrz_social_link = 0
    default toxic_pea_social_link = 0
    default tarczownik_social_link  = 0
    default urban_social_link = 0
    default silver_sextape_social_link = 0
    default kosc_social_link = 0
    default babcia_social_link = 0
    default allozaur_social_link = 0
    default mleczarz_social_link = 0
    default kibole_social_link = 0
    default harambe_social_link = 0
    default trump_social_link = 0
    default gotka_social_link = 0
    default kazuma_social_link = 0
    default duda_social_link = 0
    default lilith_social_link = 0
    default yusuke_social_link = 0
    default drukarka3d_social_link = 0
    default bilbo_social_link = 0


label start:
    label prolog:
        $ ekin = 0
        show screen global_eq_key
        show screen social_links_key
        scene bg start
        show luszcz siedzi right at slightright
        show screen clock
        play music "audio/music/wiatr.mp3"
        luszcz "Ahhh… ówielbiam siedzieć na moim klifie mondrości i obserwować z niej Skałę"
        luszcz "Ohhh… jak ja kocham mojom ojczyznę Skałę."
        luszcz "Jest taka betonowa…"
        luszcz "I jej ograniczona ilość miejsc rozrywkowo rekreacyjnych jest taka urocza…"
        luszcz "Nigdy nie zostawiłbym jej dla mieszkania w Krakowie."
        luszcz "A społeczność…"
        luszcz "Społeczność jest taka kochana…"
        $ timer += 1
        luszcz "Karzdy jest taki inny, jak gdyby w gdzieś w mieście znajdował się portal wpószczający istoty z innyh uniwersów."
        luszcz "Wszyscy mają też dziwne kryptonimy kturych nie potrafię się naóczyć"
        luszcz "Ale to jest jakby okej."
        luszcz "Dzięki temu czuję się jakbym karzdego dnia poznawał ich na nowo."
        luszcz "Co pozwala mi terz uczyć się od nich kolejnych mondrości które sprawiają, że mogę nazywać się Mędrcem ze Skały."
        luszcz "Jest jednak jeden mieszkaniec którego szczerze nienawidzę."
        $ timer += 1
        luszcz "Ksiądz…"
        luszcz "Sama myśl o nim wyprowadza mnie z ruwnowagi. A niechciałbym spaść z klifu."
        luszcz "Całe szczęście że nie chodzę do kościoła."
        luszcz "…"  
        $ timer += 1    

        play sound "audio/sfx/bell.mp3"
        "{i}Bim Bom{/i}"

        luszcz "O kurde rzeczywiście. Dziś niedziela."

        play sound "audio/sfx/bell.mp3"
        "{i}Bim Bom{/i}"

        luszcz "Dzwon zawsze dzwoni trzy razy przed mszą rzeby przypomnieć ludziom że istnieje."

        play sound "audio/sfx/bell.mp3"
        "{i}Bim Bom{/i}"

        luszcz "Fajnie by było jakby wymyślili jakiś system który nie rozwala moich ószu."

        play sound "audio/sfx/bell.mp3"
        "{i}Bim Bom{/i}"

        luszcz "Ojej… jak bije więcej razy to coś znaczyło…"

        play sound "audio/sfx/bell.mp3" 
        "{i}Bim Bom{/i}"

        luszcz "Pięć uderzeń to śmierć kościelnego…"

        play sound "audio/sfx/bell.mp3" 
        "{i}Bim Bom{/i}"

        luszcz "Sześć to porzar…"

        play sound "audio/sfx/bell.mp3" 
        "{i}Bim Bom{/i}"

        luszcz "Siedem ogłasza Sezon na misia…"

        play sound "audio/sfx/bell.mp3" 
        "{i}Bim Bom{/i}"

        luszcz "Osiem to utoniencie człowieka w Wiśle…"

        play sound "audio/sfx/bell.mp3" 
        "{i}Bim Bom{/i}"

        luszcz "Dziewięć to ogłoszenia polityczne…"

        "{i}...{/i}"

        luszcz "A dziesięć to…?"

        "{i}...{/i}"

        luszcz "Kurcze akórat tak dawno nie było dziesięciu."
        luszcz "A już poczułem żądzę krwi w moim sercu…"
        luszcz "Cóż… może następnym razem"

        luszcz "Chwila czyli w kościele bendzie o polityce"
        luszcz "Co mu znowu wpadlo do głowy"
        luszcz "Może lepiej pujdę sprawdzić."

        scene bg przed_kosciol
        play music "audio/music/kosciol.mp3"
        show luszcz zmentzony right at center
        $ timer += 5

        luszcz "Ale żem się nabiegał"
        luszcz "Mam nadzieję że zdąrzyłem przed ogłoszeniami."

        scene bg kosciol
        show luszcz zmentzony right at right

        luszcz "Myślę że tutaj ksiądz mnie nie zauwarzy."
        luszcz "Dobra, teraz tylko przesiedzieć do ogłoszeń."

        ksiadz "…to czyńcie na moją pamiątkę…"

        luszcz "Hel noł nie jestem pewien czy pamiętam wszystkie regułki"
        luszcz "Dobra będę kopiował innych"

        show luszcz modlitwa at right
        $ timer += 30

        ksiadz "lalalala"

        show kosc neutral left at center

        kosc "A niech cię, nigdy wcześniej nie widziałem cię w kościele."
        kosc "A uwierz mi, pamiętam każdą twarz, co do jednej!"

        luszcz "Erm… to dlatego że jestem tu pierwrzy raz"

        kosc "Tak też myślałem. Wiedz, że idziesz dobrą ścieżką młody."

        luszcz "(mam nadzieję że ten człowiek zaraz sobie pujdzie nie daję mu grosza.)"
        luszcz "(zwłaszcza że nie mam rzadnych drobnych. Tylko pare portfeli które zostały mi z kieszonkowego)"
        luszcz "(niestety są tak pełne że wyjęcie z nich banknota sprawi że wszystkie inne wylecą i zapełnią cały kościół dusząc wszystkich w środku.)"
        luszcz "(a tego nikt by nie chciał.)"

        kosc "…"
        kosc "Nie martw się, z daleka widziałem że kompletnie nie wiesz jak wyglądają obrzędy mszy."
        kosc "Jestem kościelnym. Jednym z moich zadań jest zbieranie pieniędzy od wiernych na utrzymanie kościoła."
        kosc "Pomyśl o tym jak o małej zapłacie za udział we mszy."

        luszcz "(Okej on serio oczekóje ode mnie pieniędzy)"



        $ config.menu_include_disabled = True
        menu:
            
            "{b}Daj (3 💰){/b}" if money >= 3:
                $ money -= 3
                $ ofiara += 3

                kosc "Jak możesz zauważyć w koszyku… ludzie wrzucają zazwyczaj banknoty dziesięciozłotowe"
                kosc "Nawet 5zł jest dobrze u nas postrzegane…"
                kosc "Jesteś pewien że jesteś w stanie tyle nam poświęcić?"

                luszcz "Podjąłem swoją decyzję."

                kosc "W takim razie niech Pan cię strzeże w szczęściu i nieszczęściu. Bóg zapłać!"
            
            "{b}Daj (2 💰){/b}" if money >= 2:
                $ money -= 2
                $ ofiara += 2

                kosc "... oh.."
                kosc "Musi ci bardzo zależeć na Bogu. Oby wszystkie twoje prośby zostały spełnione. Bóg zapłać!"
            
            "{b}Daj (1 💰){/b}" if money >= 1:
                $ money -= 1
                $ ofiara += 1

                kosc "... oh.."
                kosc "łał"
                kosc "Wspólnota jest Ci wdzięczna. Bóg zapłać"

            "{b}Nie daj nic{/b}":
                kosc "Widzę, że nie brakuje ci pieniędzy. Jednak nie planujesz się nimi podzielić?"

                luszcz "Podjąłem swoją decyzję."

                kosc "Pierwszy raz jestem w stanie uszanować. Pamiętaj jednak, że my też musimy na czymś żyć"

                luszcz "(Jebie mnie twój kościół, jak zdechniecie z głodu to nawet lepiej)"

        $ config.menu_include_disabled = False

        ksiadz "…Podajmy sobie znak pokoju."

        if ofiara >= 1:
            show kosc neutral left at slightright

            kosc "Pokój z tobą"

            luszcz "e… pokój z tobą."

            hide kosc
        
        else:
            show kosc zly left at slightleft

            kosc "..."

            hide kosc
        
        luszcz "Okej poszedł sobie"
        "{i}Teraz tylko opłatki i ogłoszenia.{/i}"

        all "Pan… kiedyś stanął na brzegu…"

        scene bg black with fade
        scene bg kosciol with fade
        show luszcz modlitwa at right
        $ timer += 5

        luszcz "Tooobą… nowy zacznę dziś łuuuuw…"
        luszcz "ah potrzebowałem tego"

        ksiadz "Dobrze zatem przejdźmy do ogłoszeń."

        hide luszcz
        show ksiadz kazanie at center

        ksiadz "Chcielibyśmy podziękować kilku osobom z tej ulicy co wtedy była poproszona o posprzątanie kościoła i przekazanie 300 złotych ofiary."
        ksiadz "Ogłaszamy że w parafii odbędzie się charytatywny koncert kolęd Zenona Martyniuka dla dzieci które chorują na doświadczanie ducha świąt miesiąc po zdarzeniu."
        ksiadz "Wstęp jest darmowy, ale zachęcamy coś podarować, gdyż 67%%  wszystkich pieniędzy idzie na leczenie dzieci z opóźnionym duchem świąt."
        ksiadz "Występ Zenona został prywatnie załatwiony przez naszego kościelnego. Pozostałe 33%% idą na rozwój kościoła."
        ksiadz "Z dzisiejszej składki policzyliśmy pięć tysięcy i trzy złote. Na tę kwotę złożyło się:"
        ksiadz "dziesięciu ofiarodawców którzy dali po dwadzieścia złotych, stu dwudziestu sześciu ofiarodawców którzy złożyli po dziesięć złotych, trzystu trzydziestu którzy złożyli po pięć złotych,"
        ksiadz "sześćset dziewięćdziesiąt czterech wiernych którzy złożyli po dwa złote, czterystu siedemdziesięciu dziewięciu wiernych którzy złożyli po złotówce."
        ksiadz "Złożono czterdzieści dziewięć pięćdziesięciogroszówek, ponadto dwadzieścia ofiar prawdopodobnie od dzieci po dwadzieścia, dziesięć, pięć, dwa i jeden grosz."
        ksiadz "Złożono także na tacę jeden euro."
        ksiadz "Za wszystkie ofiary składam serdecznie Bóg zapłać."
        ksiadz "Wszystkie te ofiary w oczach Bożych są miłe i wiele znaczą."

        $ timer += 10

        if ofiara == 3:
            ksiadz "Jednakże najwięcej znaczy ofiara jednej osoby, która włożyła do koszyka trzy całe portfele."
            ksiadz "Ich zawartość była tak obszerna, że zapełniła całą zakrystię, prawie dusząc ministrantów liczących pieniądze."
        
        if ofiara == 2:
            ksiadz "Jednakże najwięcej znaczy ofiara jednej osoby, która włożyła do koszyka dwa całe portfele."
            ksiadz "Ich zawartość była tak obszerna, że zapełniła całą zakrystię, prawie dusząc ministrantów liczących pieniądze."
        
        if ofiara == 1:
            ksiadz "Jednakże najwięcej znaczy ofiara jednej osoby, która włożyła do koszyka cały potfel."
            ksiadz "Jego zawartość była tak obszerna, że zapełniła całą zakrystię, prawie dusząc ministrantów liczących pieniądze."
        
        if ofiara == 0:
            ksiadz "Jednakże mały poranny ptaszek wyśpiewał mi że jeden z parafian postanowił wstrzymać się od dania ofiary mimo posiadania portfeli pełnych pieniędzy."

        ksiadz "Z tego właśnie powodu przechodząc do ogłoszeń związanych z polityką chciałbym zacząć od nowej ustawy która mianuje płacenie portfelami jako jedyną legalną fizyczną formę płatności."
        ksiadz "Burmistrz był w stanie wprowadzić tę zmianę natychmiastowo"

        burmistrz "to prawda.."

        ksiadz "Przechodząc do ustawy po którą nas tu zwołałem, pomijając Mszę Świętą."
        ksiadz "Jak już wszyscy wiecie, Kraków od wielu lat prowadzi owocną dla wspólnoty chrześcijańskiej ekspansję."
        ksiadz "Jeszcze przed chwilą wydawał się tak odległy, a dziś stoi u naszej granicy i ubiega się o włączenie Skały w swój obszar."
        ksiadz "Jako, iż Kraków zawsze nam dobrze służył, nie widzę w tym żadnego problemu, a nawet uważam, że przyniesie to nam same zyski."
        ksiadz "Dużo zysków."
        ksiadz "Już dziś wyjeżdżam do Krakowa na tydzień aby spotkać się z wodzem sektora rozwojowego Krakowa Bartuchem Przeździuchem i obgadać sprawę w detalach."
        ksiadz "Po moim powrocie w następną niedzielę msza odbędzie się tylko o 21:37. Będziemy na niej przeprowadzać głosowanie w którym jednoznacznie przyjmiemy ofertę krakowską i włączymy się do nowej potęgi."
        ksiadz "Życzę wszystkim miłego dnia. Bóg z wami."

        $ timer += 10

        scene bg przed_kosciol
        show luszcz neutral at center

        luszcz "Myślę, że ksiądz sobie przeskrobał."
        luszcz "Już widzę jak Bartóch wjeżdrza tu w swoim czołgu i wytyka palcem co zbórzyć i gdzie postawić wierzowce."
        luszcz "Zresztą to oczywiste że ksiądz został przekupiony. Pewnie przez ten tydzień będzie kąpał się w chajsiwie i polewał swoje ciało olejem dziecięcym."
        luszcz "Okej. Mam tydzień aby przekonać mieszkańców Skały do przeciwstawienia się księdzu."
        luszcz "To trochę jak w Personie."
        luszcz "Gdzie by się najpierw wybrać?"

        show eminem cien at slightright 

        "{i}*szturch*{/i}"

        hide eminem

        show luszcz zly at center

        luszcz "Co to ma być"
        luszcz "Nie będzie mnie random sztórchał bez przeprosin"
        luszcz "Oczekuję satysfakcji"
        luszcz "Mószę go dopaść!"

        show luszcz zly:
            linear 0.5 xalign 1.5

        $ renpy.pause(0.5)

        scene bg run1
        if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
            play music "audio/music/pole.mp3"
        else:
            play music "audio/music/pole_noc.mp3"
        $ timer += 5

        show luszcz neutral at center:
            xalign -0.5
            yalign 1.0
            easeout 0.6 xalign 0.5
        
        $ renpy.pause(0.5)

        label bieg1:
            menu:
                "{b}Gdzie teraz?{/b}"

                '{b}Idź w lewo{/b}':
                    luszcz "{i}Muszę dopaść drania!{/i}"
                    jump bieg1
                    
                '{b}Idź prosto{/b}':
                    luszcz "{i}Muszę dopaść drania!{/i}"
                    jump bieg1
                    
                '{b}Idź w prawo{/b}':
                    luszcz "{i}Ziomo pobiegł w prawo!{/i}"


        show luszcz neutral:
            linear 0.5 xalign 1.5

        $ renpy.pause(0.5)

        scene bg run2
        $ timer += 5

        show luszcz neutral at center:
            xalign -0.5
            yalign 1.0
            easeout 0.6 xalign 0.5

        $ renpy.pause(0.5)

        label bieg2:
            menu:
                "{b}Gdzie teraz?{/b}"

                '{b}Idź w lewo{/b}':
                    luszcz "{i}Ziomo pobiegł w lewo!{/i}"
                    
                '{b}Idź prosto{/b}':
                    luszcz "{i}Potrzebuję swojej satysfakcji!{/i}"
                    jump bieg2

                '{b}Idź w prawo{/b}':
                    luszcz "{i}Potrzebuję swojej satysfakcji!{/i}"
                    jump bieg2
        
        show luszcz neutral right:
            linear 0.5 xalign -0.5

        $ renpy.pause(0.5)

        scene bg run3
        $ timer += 5

        
        show luszcz neutral right at center:
            xalign 1.5
            yalign 1.0
            easeout 0.6 xalign 0.5

        $ renpy.pause(0.5)

        label bieg3:
            menu:
                "{b}Gdzie teraz?{/b}"

                '{b}Idź w lewo{/b}':
                    luszcz "{i}Ziomo pobiegł w lewo!{/i}"
                    
                '{b}Idź prosto{/b}':
                    luszcz "{i}Potrzebuję swojej satysfakcji!{/i}"
                    jump bieg3

                '{b}Idź w prawo{/b}':
                    luszcz "{i}Potrzebuję swojej satysfakcji!{/i}"
                    jump bieg3
        
        show luszcz neutral right:
            linear 0.5 xalign -0.5

        $ renpy.pause(0.5)

        scene bg run4
        $ timer += 5

        show luszcz neutral right at center:
            xalign 1.5
            yalign 1.0
            easeout 0.6 xalign 0.5

        $ renpy.pause(0.5)

        label bieg4:
            menu:
                "{b}Gdzie teraz?{/b}"
                    
                '{b}Idź prosto{/b}':
                    luszcz "{i}Potrzebuję swojej satysfakcji!{/i}"
                    jump bieg4

                '{b}Idź w prawo{/b}':
                    luszcz "{i}Ziomo pobiegł w prawo!{/i}"
        
        show luszcz neutral:
            linear 0.5 xalign 1.5

        $ renpy.pause(0.5)

        scene bg run5
        $ timer += 5

        show luszcz neutral at center:
            xalign -0.5
            yalign 1.0
            easeout 0.6 xalign 0.5

        $ renpy.pause(0.5)

        label bieg5:
            menu:
                "{b}Gdzie teraz?{/b}"

                '{b}Idź w lewo{/b}':
                    luszcz "{i}Ziomo pobiegł w lewo!{/i}"
                    
                '{b}Idź prosto{/b}':
                    luszcz "{i}Potrzebuję swojej satysfakcji!{/i}"
                    jump bieg5

                '{b}Idź w prawo{/b}':
                    luszcz "{i}Potrzebuję swojej satysfakcji!{/i}"
                    jump bieg5
        
        show luszcz neutral right:
            linear 0.5 xalign -0.5

        $ renpy.pause(0.5)

        scene bg alejka2
        $ timer += 5

        show luszcz neutral right at center:
            xalign 1.5
            yalign 1.0
            easeout 0.6 xalign 0.5

        $ renpy.pause(0.5)

        label bieg6:
            menu:
                "{b}Co zrobić?{/b}"

                "{b}Zejdż do piwnicy{/b}":
                    scene bg black with fade
                    scene bg alejka3 with fade
                    play music "audio/music/alejka3.mp3"

                    
                "{b}Może lepiej nie{/b}":
                    luszcz "{i}Nie ma tak że nie{/i}"
                    jump bieg6

        show eminem cien at slightright

        show luszcz neutral at left

        nikt "Zostaw mnie w spokoju!! Czego ode mnie chcesz.."

        luszcz "Sztórchnąłeś mnie. Ta znieawaga krwi wymaga. Oczekuję satysfakcji."

        nikt "Uwierz mi… nie chciałbyś się ze mną teraz pojedynkować."

        luszcz "A czm?"

        scene bg black with fade
        scene bg alejka3v2 with fade

        show eminem sad at slightright

        show luszcz neutral at left

        cid "Nie jestem teraz w najlepszym miejscu mentalnie."

        luszcz "(O boże to cid z mojej ulubionej chińskiej bajki, całe szczęście że nie chce się bić)"
        luszcz "co się stało?"

        cid "Jest taki jeden raper… i jestem jego największym fanem."
        cid "Jego bary są takie badass"
        cid "I udało mi się go kiedyś spotkać"
        cid "I się zaprzyjaźniliśmy"
        cid "I zaoferował mi żebym pisał słowa do jego piosenek w zamian za to że nikomu nie powiem… I tu sobie siedzę i piszę."

        luszcz "To jak miałeś nie mówić to czemu mi to mówisz"

        cid "Trudno mi w to uwierzyć… ale chyba nie jestem tu najlepiej traktowany."
        cid "Znaczy, kocham swojego idola i zrobiłbym dla niego wszystko, ale…"
        cid "Nie dostaję w ogóle jedzenia. Czasem zjadam myszy jak jakieś się wstawią."
        cid "Jedyna woda jaką mam pozwolenie pić to święcona sprzed kościoła…"
        cid "I w sumie to nigdy nie mogę opuszczać pracowni poza z wyjątkiem mszy niedzielnych."
        cid "I mam zakaz rozmawiania z ludźmi.. musiałem się też odciąć od rodziny.. i.."

        luszcz "Czemu pozwalasz się tak kontrolować"
        luszcz "Nie jesteś przypadkiem chodzącą atomuwkom?"

        cid "Nie mogę zawieść swojego idola..!"
        cid "Tyle mu zawdzięczam i jest taki tuff… widzę że nie jestem traktowany najlepiej ale nie ma mnie na tyle żeby mu się przeciwstawiać.."

        luszcz "imo"
        luszcz "weź się w garść"
        luszcz "nie przydupasój komuś bo wydaje się fajniejszy niż ty"

        cid "hmm… noo…. moze masz racje…"

        luszcz "chodź idziemy z tej ciemnicy literalnie nic cię nie trzyma"

        cid "ig…"

        show eminem neutral reka at slightleft

        nikt "STOP!!!" with vpunch

        show eminem neutral reka right at slightleft

        nikt "Fuck you!"

        show emina neutral at right

        emina "You can’t let him out!! There can only be one Eminem in Shadows!! And thats Me!! Motherfucker!!"

        luszcz "O kurcze emina"
        luszcz "Kiedy on tu pszyszedł"

        emina "Fuck you! I was here the whole time!"
        emina "Im just very slim… and very shady"

        cid "Jak tu byłeś cały czas to nie mamy nic do omówienia."
        cid "Nareszcie wybiła godzina wyzwolenia!"

        emina "Fuck you!! You wont get outta here alive!!"

        scene bg black with fade
        scene bg alejka3v3 with fade
        
        show luszcz fight at sojusznik1
        show eminem reka fight at sojusznik2
        show emina fight at wrog3

        ""

        show eminem reka fight:
            xalign 0.35
            yalign 0.50

        eminem "Cofnij się chłopcze, ja się nim zajmę"

        luszcz "Panie Shadow, ale ja panu pomogę"
        luszcz "Ja w domu wydrukowałem sobie taki sam miecz jak pan ma i dużo trenowałem"
        luszcz "I biegałem nago wokół ogniska jak pan"
        luszcz "Ja mogę pomóc zobaczy pan"
        luszcz "Pokażę panu jak mogę być użyteczny!"

        menu:
            "{b}Zaatakuj Eminema":
                "Łuszcz wyciągnął swoją gitarę wziął zamach i zaczął biec w kierunku Eminema"
                "Niestety po kilku krokach jego prawa noga napotkała kamień iiii…"
        
        scene bg black with fade
        scene bg alejka3v2 with fade

        show luszcz wtf at left
        show eminem bezreki at center 
        show emina neutral at right
        
        play sound "audio/sfx/krzyk.mp3"
        cid "Ała kurwa moje ręka"
        cid "Japierdole, ale to kurwa boli"

        luszcz "Jezus maria krew jest wszędzie"

        cid "Jebane lata treningu dzień w dzień by stać się niepokonany po to tylko by jakiś debil przewrócił się na kamieniu i mi odjebał rękę!"

        luszcz "Nie, panie Cidzie ja nie chciałem to był wypadek"

        cid "Wypadek? Odrąbałeś mi rękę idioto!"
        cid "Jak z tego wyjdziemy, żywi to będę Ci to codziennie wypominał"
        cid "No, ale teraz mamy ważniejsze zmartwienie i skoro nie mam ręki to musisz mi pomóc"

        eminem "Księżyc zrobił się krwawy"

        $ eminem_sojusznik = 1
        $ liczba_sojusznikow += 1
                
        jump fight01

        label after_fight01:
            $ eminem_sojusznik = 0
            $ liczba_sojusznikow -= 1
            scene bg alejka3v2 with fade
            show luszcz spi at left
            show eminem spi at slightleft
            show emina spi at right
        
        play music "audio/music/alejka3.mp3"
        if fight01_przegranko < 12:
            $ teamlvl = teamlvl + 110 - 5*fight01_przegranko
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

        $ fight01_przegranko = 0
        ""
        
        cid "..."

        luszcz "..."

        play sound "audio/sfx/stand_up.mp3"
        "{i}*głośnik* can the real slim shady please stand up *głośnik*{/i}"
        show eminem neutral at slightleft

        $ renpy.pause(0.5)

        emina "nie denerwuj mnie"

        scene bg black with fade
        scene bg rynek with fade

        if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
            play music "audio/music/pole.mp3"
        else:
            play music "audio/music/pole_noc.mp3"

        show luszcz neutral at slightleft
        show eminem neutral at slightright

        cid "Wielkie dzięki za pozbieranie mnie do kupy. Czy mogę się jakoś odpłacić?"

        menu:
            "{b}akszuli...{b}":
                $ wypadek1 = 1
                $ social_links["gotka"]["description"] = "Mogę do niej przyjść z moim problemem..."
                jump akszuli

            '{b}Idź lepiej do szpitala zanim się wykrwawisz{/b}':
                cid "Ale tu nie ma żadnego szpitala… tylko jakiś skibidi lekarz pracujący w aptece."
                luszcz "(Rzeczywiście, gdzieś w Skale był lekaż pracujący w aptece… mugłbym go do niego zabrać)"
                menu:
                    "{b}Dobra chodź ze mną{b}":
                        $ wypadek1 = 1
                        $ social_links["gotka"]["description"] = "Mogę do niej przyjść z moim problemem..."
                        jump akszuli

                    "{b}Jakoś sobie poradzisz{/b}":
                        luszcz "Jakoś sobie poradzisz"

                        cid "To przynajmniej w podziękowaniu weź tą Tutorialową Wodę Święconą którą udało mi się ukraść z kościoła"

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
                        $ ile_item += 1
                        $ woda += 1
                        $ ekin = 1
                        $ social_links["eminem"]["known"] = True
                        $ social_links["eminem"]["description"] = "Prawdziwa Sigma nie potrzebuje nikogo do pomocy!"
                        $ social_links["eminem"]["background_color"] = "#c01e1e"

                        cid "Włożyłem ją do twojego ekwipunku, który znajduje się koło twojego brzusia"
                        cid "Wiedziałeś że wciskając E możesz otworzyć ekwipunek, a B brzusio?"

                        jump wodaswiecona
        label akszuli:
            luszcz "Akszuli…"
            luszcz "Jestem na misji żeby przekonać mieszańców Skały do przeciwstawienia się księdzu który dla własnego dobra sprzedaje nas i naszą Ojczyznę."
            luszcz "Każda pomoc by się przydała."
            luszcz "Nawet jeśli jesteś niepełnosprawny"

            cid "To byłby mój zaszczyt"
            cid "Już nigdy nie będę lizał stópek autorytetom!"

            $ eminem_sojusznik = 1
            $ liczba_sojusznikow += 1
            luszcz "(Poczułem poteżną falę pewności siebie płynącej od Cida...)"

            play music "audio/music/mope.mp3"
            scene bg interrogation_room with pushup
            show luszcz prison at slightright
            show bartuch neutral at slightleft
            bartuch "Byłem zdumiony waszą sprawnością w walce."
            bartuch "Lecz ty nie wyglądasz na specjalnie silnego..."
            bartuch "Powiedz! Kto ci pomaga!?"

            scene bg rynek with Fade(1.0, 0.5, 1.0, color="#fff")
            show luszcz neutral at slightleft
            show eminem neutral at slightright

            $ renpy.pause(0.5)

            $ ekin = 1
            $ social_links["eminem"]["known"] = True
            
            $ renpy.music.set_volume(0.25, delay=0.3)
            show social_credits zorder 15 with dissolve
            play sound "audio/sfx/tarot.mp3"
            $ renpy.pause(14.0)
            hide social_credits with dissolve
            $ renpy.music.set_volume(1.0, delay=0.3)

            play music "audio/music/pole.mp3"
            stop sound

            luszcz "aaaa, cos łaskocze mnie w brzuszku!"

            cid "To musi być więź, którą udało nam się stworzyć."
            cid "Kliknij B jak Brzusio, by ją zobaczyć"

            cid "A i jeszcze jedno..."
            cid "W ramach podziękowania mam dla ciebie Tutorialową Wodę Święconą którą udało mi się ukraść z kościoła"

            $ ile_item += 1
            $ woda += 1
            

            cid "Włożyłem ją do twojego ekwipunku"
            cid "Wiedziałeś że wciskając E możesz otworzyć ekwipunek?"

            menu:
                "{b}Tak{/b}":
                    luszcz "oczywiście że tak"
                    luszcz "dzięki za leczonko"

                    cid "Nie ma sprawy"
                    $ eminem_wybory = 2

                    luszcz "Dobra, to tym razem serio"
                    luszcz "Gdzie by się najpierw wybrać?"

                    hide luszcz
                    hide eminem
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        play music "audio/music/pole.mp3"
                    else:
                        play music "audio/music/pole_noc.mp3"
                    jump rynek
                
                "{b}Nie{/b}":
                    luszcz "oczywiście że nie"
                    luszcz "dzięki za leczonko"

                    cid "Nie ma sprawy"
                    $ eminem_wybory = 2

                    luszcz "Dobra, to tym razem serio"
                    luszcz "Gdzie by się najpierw wybrać?"

                    hide luszcz
                    hide eminem
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        play music "audio/music/pole.mp3"
                    else:
                        play music "audio/music/pole_noc.mp3"
                    jump rynek
        
        label wodaswiecona:
            menu:
                "{b}Tak{/b}":
                    luszcz "oczywiście że tak"
                    luszcz "dzięki za leczonko"

                    cid "Nie ma sprawy, miłego życia"

                    luszcz "Miłego"
                    $ eminem_wybory = 1

                    hide eminem
                    show luszcz neutral at center

                    "{i}*Cid odchodzi z grymasem bólu na twarzy*{/i}"

                    luszcz "Dobra, to tym razem serio"
                    luszcz "Gdzie by się najpierw wybrać?"

                    hide luszcz
                    hide eminem
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        play music "audio/music/pole.mp3"
                    else:
                        play music "audio/music/pole_noc.mp3"
                    jump rynek

                "{b}Nie{/b}":
                    luszcz "oczywiście że nie"
                    luszcz "dzięki za leczonko"

                    cid "Nie ma sprawy, miłego życia"

                    luszcz "Miłego"
                    $ eminem_wybory = 1

                    hide eminem
                    show luszcz neutral at center

                    "{i}*Cid odchodzi z grymasem bólu na twarzy*{/i}"

                    luszcz "Dobra, to tym razem serio"
                    luszcz "Gdzie by się najpierw wybrać?"

                    hide luszcz
                    hide eminem
                    if timer >= 360 and timer <= 1200 or timer >= 1800 and timer <= 2640 or timer >= 3240 and timer <= 4080 or timer >= 4680 and timer <= 5520 or timer >= 6120 and timer <= 6960 or timer >= 7560 and timer <= 8400 or timer >= 9000 and timer <= 9840 or timer >= 10440 and timer <= 11280:
                        play music "audio/music/pole.mp3"
                    else:
                        play music "audio/music/pole_noc.mp3"
                    jump rynek




                
            



