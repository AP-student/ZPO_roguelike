# ZPO_roguelike

1. Board:

Plansza 10x10 składa się z czterech biomów 5x5. Klasa Board ma posiadać cztery instancje podklas klasy Biome.

2. Bioms:

Klasa Biome posiada instancje potworów i (potencjalnie) skrzyń bądź innych obiektów. Każda z podklas klasy Biome ma dodatkowo własne właściwości (dodane później) lub specjalne wydarzenia (dodane później):

    - Ordinary - brak efektów,
    - Fire - burn(1,1), sight(1),
    - Forest - heal(1,1),
    - Ice - slip(),
    - Underground - sight(-1),
    - Sea,
    - Desert.

3. State:

Stany działają na gracza, niezależnie od tego, czy zostały do niego przypisane tylko na czas walki (fight_states) czy całej podróży w danym biomie (biome_states). Są przypisywane metodami odpowiednio setFightStates oraz setBiomeStatess. Stany walki aktywują się co rundę w czasie walki, stany biomu aktywują się przy każdym ruchu po planszy i co rundę w czasie walki w danym biomie:

    - burn(power, no_of_rounds) - zadaje obrażenia o mocy power przez no_of_rounds,
    - heal(power, no_of_rounds) - leczy o power przez no_of_rounds,
    - sight(change) - zwiększa lub zmniejsza zasięg widoku planszy o change (domyślny zasięg to 2 po prostej i 1 po skosie),
    - slip() - randomowo przesuwa bohatera o 1 pole w losowym kierunku w trakcie próby przemieszczenia się na inne pole, stan występujący jedynie w biomie Ice.

4. Alive:

Klasa o polach life_ (życie) i power_ (siła), charakteryzująca Monster i Hero.

5. Entity:

Obiekt pojawiający się na planszy. Ma współrzędne x_ i y_. Pozostałe dane mieszczą się w klasach:

    - Monster - zawiera w kompozycji klasy Alive i Entity,
    - Chest - zawiera 2-4 losowe przedmioty będące osobnymi obiektami (np. Sword, Chestplate, HealingPotion).

6. Monster:

Monster posiada podklasy:

    - BasicMonster - dziedziczy po Monster, dodaje pole aggression_ (agresja) przyjmujące wartości True lub False, pozytywna agresja sprawia, że potwór sam atakuje bohatera, jeśli ten znajdzie się na sąsiadującym polu (po linii prostej),
    - SemiBasicMonster - dziedziczy po BasicMonster, dodaje pola dodge_rate_ (prawdopodobieństwo uniku), block_rate_ (prawdopodobieństwo bloku), block_power_ (maksymalna wartość zablokowanego ataku),
    - SemiBoss - dziedziczy po SemiBasicMonster, aggression_ jest zawsze negatywne, dodaje pola attack_effect_ (nakładany na bohatera efekt walki) i attack_rate_ (prawdopodobieństwo nałożenia danego efektu),
    - Boss - dziedziczy po SemiBoss, dodaje pole parry_rate_ (ułamek zablokowanego ataku odbity z powrotem do atakującego).