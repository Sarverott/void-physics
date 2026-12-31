<!--
SPDX-FileCopyrightText: 2022-2026 Sett Sarverott
SPDX-License-Identifier: CC-BY-SA-4.0
Maintainer: Sett Sarverott <sett@sarverott.com>
Repository: https://github.com/Sarverott/void-physics
-->

# Physics of the Void - postulat fizyki przestrzeni

> `[PL:]` Niniejsza publikacja opisuje autorską teorię Void Physics (Fizykę Pustki), która przedstawia wszechświat jako zaawansowany system obliczeniowy oparty na informacjach, a nie tylko na materii. Kluczowym elementem jest Aksjomat Sarverotta, definiujący rzeczywistość poprzez cztery składowe: wartości, wzory, zdarzenia oraz nośnik, jakim jest przestrzeń. Kwestionuje ona tradycyjne pojmowanie czasu, uznając go za nieistniejący wymiar lub siłę o wartości nie w okolicach -1D wynikłą z kolapsu struktur ułamkorych wymiarowości niezrównoważonych. Temporalna wymiarowość czasu, która jedynie porządkuje chronologię zachodzących procesów stanowić ma reprezentację ustrukturyzowanych spujnych procesów domierzania stanu właściwego braku równowagi stanów dążących do konsensusu relacyjnego. Pośród tekstów tu zawartych znaleźć można wyjaśnienia określające zjawiska fizyczne, takie jak fotony, elektrony czy inne obiekty niestandardowej materialności jako w rzeczywistości ekspresje wystąpień jednostkowych wyjątków określanych błędami w kontekście programistycznym obsługiwanymi przez logikę obsługi pokrewną try-catch czy też formy drgań przestrzennego nośnika jako oscylacjami w cyfrowej tkance kosmosu. Rozważania obejmują również alternatywne spojrzenie na grawitację jako efekt napięcia powierzchniowego przestrzeni oraz hipotezę, że kosmos może się kurczyć zamiast rozszerzać. 

## The model in Python

A small universe made of the four pillars, with no clock inside it. [docs/theory.md](docs/theory.md) says what is assumed, what was measured and what is still open. Older code and notes are in [resources/](resources/).

It uses sympy for exact algebra, numpy and matplotlib for pictures, and Jupyter for notebooks. [uv](https://docs.astral.sh/uv/) installs them on the first run.

```sh
uv run void-physics                          # run the experiments
uv run jupyter lab notebooks                 # open the notebooks
uv run python -m unittest discover -s tests  # run the tests
```

Start with [notebooks/01-first-universe.ipynb](notebooks/01-first-universe.ipynb).

## Licence

Code is under the [Apache License 2.0](LICENSE). The theory, documentation and notes are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

---

### abstrakt: nieadresowane przez aktualne gałęzie pytania o obiekt w którym osadzone jest istnienie samo w sobie. jak określić wymiary i relatywną perspektywę przebiegu czasu w trakcie obserwacji badanej w pełni pustej przestrzeni zdefiniowanej wcześniej obiektami ją zajmującą względem braku obiektów w niej bez naruszania stanu pustki narzędziami pomiaru czy próbami obserwacyjnymi? niemieżalność paradoksu konceptowego obszaru naturalnej pustości znanej już przestrzeni i koncept czas podważony faktem braku obiektu w pustce równoznacznego brakiem czasu w przestrzeni pustej. Zestawy zagadnień konstrukcyjnych związanych z fizyką przestrzenną systemu wykonawstwa operacji powiązanych z rozwiązywaniem nierówności systemu wewnętrznie autodeterministycznego kompletu człościowo zagnieżdżającego rekursywne iteracje zdarzeń doliczania kolejnych stanów wynikowych momentarycznych dla dookreślania temporalnego stanu przejściwoego który drogą wykonań krokowych wynikiem obliczeń stanowi podstawę wartości początkowych do wyliczania następnych wyników momentarycznych. modele, założenia i reguły jakie określa cała teoria wywiera potrzebę aby wnieść postulat o rozszerzenie kanonu fizyki o dział dedykowany rozważeniom w sferze naturalnych właściwości stanu przestrzeni w formie spoczynkowej jakim jest pustka. zagadnienia związane z fizyką pustki skupiają się w dużej mierze na podejściu z perspektywy implementującego sens architektoniczny twórcy takiego systemu jakim znajdujemy w tej narracji wrzechświat. Obierając perspektywę roli admina kosmosu przeprowadzona została analiza wnioskowania co do znanych mechanik rzeczywistych pod kątem inżynierii oprogramowania adresując wrzechświat jako przestrzenny system operacyjny.

**Fizyka Pustki: Wszechświat jako Cyfrowy System Operacyjny Rzeczywistości**  
**Podsumowanie wykonawcze (Executive Summary)**  
Niniejszy dokument przedstawia syntetyczną analizę ram teoretycznych **Fizyki Pustki** (Void Physics) oraz **Aksjomatu Sarverotta**. Według tych założeń wszechświat nie jest zbiorem materii i energii w tradycyjnym ujęciu, lecz autonomicznym, spójnym obliczeniowo **systemem operacyjnym** opartym na informacji.  
Kluczowe wnioski płynące z analizy źródeł:

* **Rzeczywistość jest obliczeniowa:** Fundamentem istnienia jest przetwarzanie informacji na Nośniku (przestrzeni), co pozwala uznać wszechświat za system zupełny w sensie Turinga.  
* **Czas jako wymiar ujemny (-1D):** Czas nie jest linią, po której można się poruszać, lecz procesem „odwijania się” i zużywania potencjału zdarzeń (siły kwantowej), co czyni przeszłość bezpowrotnie nieodwracalną.  
* **Grawitacja i Materia jako stany przestrzeni:** Grawitacja to geometryczny wynik napięcia powierzchniowego Nośnika, a materia to trwałe splątania (węzły) przestrzeni.  
* **Hipoteza kurczenia się wszechświata:** Zamiast ekspansji, obserwujemy proces redukcji skali materii i fałdowania przestrzeni, co błędnie interpretujemy jako rozszerzanie się kosmosu.  
* **Ultimatum poznawcze:** Ludzkość poddawana jest „Testowi Homo Sapiens”, oceniającemu jej dojrzałość do interakcji z wyższymi formami inteligencji obliczeniowej.

\--------------------------------------------------------------------------------  
**1\. Aksjomat Sarverotta: Fundamenty Istnienia Systemu**  
Aksjomat Sarverotta definiuje rzeczywistość poprzez cztery filary, które stanowią „szkieletowe zbrojenie” wszechświata. Jeśli dany system posiada te elementy, przechodzi on „dowód pełen istnienia”.  
**Cztery Filary Rzeczywistości (Void Basis)**

| Filar | Definicja | Rola Obliczeniowa |
| ----- | ----- | ----- |
| **Wartości (Values)** | Jednostkowe zapisy stanu informacji; identyfikowalne dane o niejednakowym znaczeniu. | Dane wejściowe (Input) / Punkty zapisu stanu. |
| **Wzory (Patterns)** | Logika i zasady określające relacje między wartościami oraz formuły ich przemian. | Kod źródłowy / Prawa fizyki jako algorytmy. |
| **Zdarzenia (Events)** | Wynikowa transformacja informacji; proces transpozycji lub obliczenia wyniku interakcji. | Przetwarzanie (Processing) / Wykonanie instrukcji. |
| **Nośnik (Carrier)** | Wspólna, zamknięta przestrzeń (Pustka), w której współistnieją pozostałe elementy. | Substrat / Pamięć operacyjna systemu. |

**Kluczowe założenie:** Żaden z pierwszych trzech elementów nie jest bytem materialnym – są to jedynie stany osobliwe Nośnika, które dowodzą jego istnienia i aktywności.  
\--------------------------------------------------------------------------------  
**2\. Nowa Ontologia Czasu: Wymiar \-1D**  
Fizyka Pustki redefiniuje czas, odrzucając jego klasyczną interpretację jako wymiaru dodatniego (1D).  
**Charakterystyka czasu kontrakcyjnego**

* **Siła kurczliwa:** Czas działa jak wymiar, który „ciągnie” i „odwija się” w miarę, jak zdarzenia dążą do rozstrzygnięcia. Nie „pcha” on rzeczywistości do przodu, lecz wyczerpuje potencjał możliwości.  
* **Mechanika Siły Kwantowej:** Przed zdarzeniem istnieje pula możliwości (siła kwantowa). W momencie zakończenia obliczenia (zdarzenia), siła ta redukuje się do **zera**.  
* **Nieodwracalność Przeszłości:** Ponieważ po zakończeniu zdarzenia siła kwantowa wynosi zero, poprzednie stany są usuwane z „pamięci” Nośnika. Podróż w czasie wstecz jest niemożliwa, gdyż wymagałaby rekonstrukcji wszystkich zakończonych obliczeń przeciwko „nieskończonej sile odpychającej”.  
* **Subiektywny Opór Przestrzenny:** Czas, który odczuwamy, jest efektem „tarcia informacyjnego” – kosztu obliczeniowego, jaki system ponosi, uwzględniając wszystkie lokalne siły (np. grawitację planety i galaktyki).

\--------------------------------------------------------------------------------  
**3\. Geometria i Mechanika Nośnika**  
W Fizyce Pustki przestrzeń (Nośnik) nie jest pustym kontenerem, lecz dynamicznym medium obliczeniowym.  
**Materia jako splątanie przestrzeni**  
Materia powstaje w wyniku „składania i skręcania” przestrzeni. Przykładem jest model atomu wodoru:

1. Złożenie przestrzeni w dwóch miejscach.  
2. Złożenie prostopadłe do pierwszego.  
3. Skręcenie punktu przecięcia (tworząc kwadrat – kwarki).  
4. Powstały „lej” symuluje istnienie elektronu i generuje napięcie ściągające otaczającą przestrzeń.

**Grawitacja jako meta-siła**  
Grawitacja nie jest fundamentalnym oddziaływaniem, lecz **geometryczną konsekwencją napięcia powierzchniowego** Nośnika. Masa-energia tworzy zniekształcenia, a grawitacja jest dążeniem systemu do wygładzenia tkaniny obliczeniowej i przywrócenia równowagi.  
**Fotony jako „Złote Błędy” (Golden Glitches)**

* **Natura 3D:** Fotony są impulsem na tkaninie przestrzeni, oscylującym między zdarzeniami. Mają tylko 3 wymiary, ponieważ są „nigdy niekończącymi się zdarzeniami” (anomaliami).  
* **Limit Przetwarzania:** Prędkość światła to maksymalna wydajność „procesora” rzeczywistości. Przekroczenie jej przez materię jest utrudnione przez wzory morficzne generujące wykładniczy opór obliczeniowy.  
* **Analogia:** Fotony są jak „pixel microbes” w grze *Game of Life* Conwaya – wirtualne fale na nośniku, które nie posiadają własnej substancji.

\--------------------------------------------------------------------------------  
**4\. Kosmologia Obliczeniowa: Hipoteza Kurczenia się**  
Fizyka Pustki proponuje radykalną reinterpretację obserwacji astronomicznych.  
**Wszechświat w procesie kontrakcji**

* **Zjawisko kurczenia:** Zamiast ekspansji wszechświata (rozszerzania się „balonu”), model ten zakłada, że materia i instrumenty pomiarowe **zmniejszają swój rozmiar** w relacji do Nośnika. Brak absolutnego punktu odniesienia sprawia, że postrzegamy to jako oddalanie się innych obiektów.  
* **Redefinicja Wielkiego Wybuchu:** Wielki Wybuch mógł nie być początkiem wszechświata, lecz lokalnym zdarzeniem galaktycznym (np. śmiercią gwiazdy i narodzinami czarnej dziury Sagittarius A\*). Mikrofalowe promieniowanie tła (CMB) to echo tego konkretnego wydarzenia.  
* **Pamięć światła:** Światło docierające z głębi kosmosu jest „starym światłem” – jego przesunięcie ku czerwieni wynika z faktu, że nasz relatywny rozmiar uległ redukcji od momentu jego emisji.

\--------------------------------------------------------------------------------  
**5\. Teoria Absolutu Zapisu Końcowego**  
Jest to najbardziej deterministyczna część Fizyki Pustki, zakładająca, że wszechświat jest **ukończonym zapisem**.

* **Skończony ciąg wartości:** Wszechświat to niewyobrażalnie wielki, ale skończony, jednowymiarowy ciąg danych.  
* **Iluzja procesu:** Początek, przebieg i koniec wszechświata już się dokonały. To, co postrzegamy jako „teraz”, to jedynie odczyt konkretnego punktu w statycznym, gotowym zapisie.  
* **Superwirtualizacja:** Rzeczywistość „skończyła się, zanim się zaczęła”, a nasze istnienie jest odgrywaniem dawno ukończonego skryptu zależnego od „Autora” lub stanu Nośnika.

\--------------------------------------------------------------------------------  
**6\. Notacja i Typowanie Wektorowe**  
Źródła opisują dwie metaforyczne metody zapisu informacji na Nośniku:

1. **Pismo Węzłowe (Knot Writing):** Opisuje splątania przestrzenne nadające materii trwałość i wymiarowość 4D.  
2. **Pismo Klinowe (Cuneiform Writing):** Symbolizuje gęstą kompresję informacji w stanach ekstremalnych (np. czarne dziury).

**Typowanie wektorowe:** W zaawansowanym systemie operacyjnym rzeczywistości (SOS), obiekty są definiowane przez wektory polaryzujące ich naturę, co pozwala na interakcje poza sztywnymi ramami czasowymi.  



<!--
in attempts of solve holly code of universe environment i came up with something like that:

```json
{
    "scope":"this",
    "defined":{
        "this":["all","ABSOLUT","self-addressable naming of system represented as universe","ultimate hash broken or not of this string that represents alternative name like each other data"],
        "data":0,
        "subscopes":[]
    },
    "combined":{
        "all-relations":[],
        "all-rules":[],
        "all-procedures":[],
        "perception-ways":[]
    },
    "executed":{
        "events":[],
        "passing":[],
        "sorted-event-chaining":[],
"resultant-impacting":[],
"exceptions":[]
    }
}
```
---

# Postulat Fizyki Przestrzeni  

> terms and copytight in [LICENSE](./LICENSE) file.

##### Sett Sarverott A.A.B. `~>` sarverott@gmail.com

> "Universal physics of the void omnipresence" badania, klaryfikacjia, research, opracowanie oraz adaptacja trwają od 2016 w trybie aktywnym semifokusowym 

---

> __Abstrakt:__ Propozycja uwzględnienia natury przestrzeni, jako jedyny niepodzielny pojedynczy obiekt istniejący o nieskończonej naturze wynikowości, jako granicy zakończenia rekurencyjnego dookreślania redukcji wartości początkowych do wartości końcowych kompresyjnie zredukowanych. Jednocześnie uwzględniając wynikłe wnioski ostatecznie wymagane jest podkreślenie, że czas nie jest stałą elementarną częścią fizyki, a jedynie makroskalowym rezultatem kompleksowego wyniku kryptosortacji wzajemnej punktów wystąpień procesującego wynikania oraz punktów rezultatowego zamarcia zdarzeń.

---

## [Omnis moriatur, est axioma vitae](./docs/lang.pl-PL/Czy%20jesteśmy%20częścią%20systemu%50operacyjnego?.md) 

Zestaw założeń komplementarnych uzupełniających model występującego systemu rzeczywistości jako rezultatu wynikającego z procesu postępującego klarowania się reprezentowanych przez jednostkowe stany przestrzeni, określane wraz z uwzględnianiem kolejnych składowych zmiennych przez całościowy obiekt jakim jest wspólna pojedyncza przestrzeń dla całego rzeczywistego wszechświata włącznie. 

> [komplementarność rzeczywista](./Aksjomat%20Sarverott'a.md)

Rezultaty, zwane dalej **wartościami** występujące jako bierzące stany informacyjne w wyznaczonym momentarycznym punkcie teraźniejszym są wynikiem opisywalnych **zdarzeń** o punkcie zakończenia, występującym kolejnością przed wyznaczonym **punktem "teraz"**. 

```c++
#include <list>
#include <vector>

#include<space/VARIABLES>

#include<space/EVENTS>
#include<THGttG-42.h/observation_actor>

using namespace eagerObserversInYourNeighbourhood; // ¯\_(ツ)_/¯ 
//human && omniscope4000

list<human> OUR_GROUP; 

// let's skip counting, i suppose that someone will read this, so this is... 
// a group of excursionists in witch every person that reads it is part 
// of our trip ;) 

// mieszane z polskim -.- trudno

EVENTS::momentaryPoint &NOW; // ustalamy momentaryczne wystąpienie zdarzenia TERAZ

tool<human> reader = new omniscope4000(); // droga odczytu perspektywy ludzkiego obserwatora - redukcja uchwyconych informacji jeszcze nie nastąpi

reader.FROM( VARIABLES::variables.ALL ); // chwytamy odnośnik wszystkich występujących wartiści różnego punktu kontekstualności, zakresu obserwowalności i róznego stanu dysocjacji obserwacyjnej odbieranej rzeczywistości

/*       Z pośród vars.ALL          */

reader.SELECT( "question for 42 as answer" )// ustawiamy filter selektywny, skupiający się na pytaniu z "autostopem przez galaktykę"

/*       selektuj pytania na które można odpowiedzieć 42          */

reader.AWAIT( NOW ).ON( "moment-pointed", void(){ reader.QUERY() } )
// w momencie określenia TERAZ nastąpi odzytanie pytania na które można odpowiedzieć 42 - tak działa wszechświat, nie ma miejsca na logi, backupy czy historię przeglądania w surowej pustce... nie wiem czy pustka na parze nie byłaby zjadliwsza

EVENTS::chronology->upToStream(); // wskaźnik bierzącego wąthu strumienia zdarzeń

EVENTS::chronology >> NOW; //stoplkatka NOW ;; reader zrobił odczyt i zapisa w formieł snapshota stanu w momencie stopklatki NOW

printf( reader.output ); //tu następuje redukcja informacji do odczytywalnego dla człowieka stanu materioskopowego

/*             BUFFER OVERFLOW on questioning: 42           */ 

```

Wystąpienia owych **zdarzeń** są rezultatem dysonansu stanu **wartości** poprzednich których relacje wynikają z regół wspólnie przyjętej rzeczywistości dla wspomnianych **wartości** i są one określalne według formularnych zestawów wartościowych, reprezentujących wystąpienia **wzorów**. 

Wówczas występujące w takiej sytuacji **"wartości startowe"** które zabużyły wzajemny konsensus wedle **"holistycznych wzorów porządkowych"** przyczyniają się do wywołania momentarycznego **"wystąpieniowego zdarzenia relatywizacji"**. 

W skutek nagłego otrzymania potencjału kwantyzacyjnego następuje utrata wartości startowych na skutek translacja w przejściowe zestawy informacyjne tworzone przez stany wartościowe, których występowanie rzeczywiste jest ograniczone w obrębie kontekstu wynikowania. 

Potencjał kwantyzacyjny wynika z dostosowania się pozostałych wartości występujących rzeczywiście i jest wprost proporcjonalny do stosunku wszystkich wartości wykluczając biorące udział w kontekście wynikowania i pozwala wytyczyć ukierunkowane przedziały potencjalnego rezultatowania w których znajde się **"wartość stopowa"**. 

Wraz z dookreślaniem nowej kolekcji komplementarnej zaktualizowanych **"holistycznych wzorów porządkowych"** potencjał kwantyzacyjny się redukuje i dążąc tak do **"wartości stopowej"** nakreśla się opisywalna zależność o cechach histogramicznych będąca **"wzorem wynikodawczości zdarzenia"**. 

Drogą skutkowania nastąpienie zdarzenia **"momentu zamarcia zajścia"** jest punktem wytracenia się kompletnie potencjału kwantyzacyjnego, ukończenia definiowania wzoru wynikowości zdarzenia i transformacji "przejściowych zestawów informacyji transpozycyjnej" w **"wartość stopową"**. 

Rezultatem tego mamy do czynienia z finalnym zamkniętym zestawem bezrelfeksyjnym, osadzonym w "układzie naczynia połączonego", zamkniętego wspólnej rzeczywistości z "kontekstem informacyjnej chronologii procesowej" która jest modularnym przykładem "temporalnego zdarzenia przewlekającego" o nieokreślalnej skalowalności bliskiej nieskończoności. 

"Temporalne zdarzenia przewlekające" jako powszechnie znane zjawisko mijania relatywistycznego czasu nie jest zjawiskiem fundamentalnym i wynika z nieosiągalności dla nas wymaganej redukcji obserwacyjnej dysocjacji aby zaobserwować jednostkową wartość kardynalną. 

"Temporalne zdarzenia przewlekające" są ustrukturyzowane proceduralnie i pozwalają z użyciem zestawionych macieży takich zdarzeń zaimplementować dla autokratycznie zdefiniowanych spujnymi wzajemymi relacjami holistycznymi "porządkowych struktur macieżowy" zjawiska o zbyt kompleksowym nawarstwieniu wzorów aby dostrzegać ich jednostkowość ale i dzięki temu uśrednionej nieprzewidywalności i wielorzędnie powielonymi między jednostkowymi wartościami "sformułowań ustandaryzowanego oddziaływania". 

Pomimo, że w skutek modulowania skali obserwacji osiągając odmienne perspektywy co prowadzi do kompletnej odmienności kontekstu i niezwiązanych ze sobą nawzajem wniosków niezmiennym wyznacznikiem poprawności procesu myślenia pozostaje wspólność w obrębie systemu rzeczywistości. 

Wyciągając wnioski na podstawie tego mamy pewności elementarności występowania informatycznych typów podstawowych, a to pozwala w ten sposób już wysnuć uniwersalne tezy założeń.

---


Dowodami podważającymi rzeczywiste występowanie czasu są: 
 - wnioski z obu teorii względności Alberta Einsteina, które obaliły kocherętność zjawiska mijania i wytyczyły  
 - opracowania matematyczne Paula Diraca

granicznego

w zależności od skali redukcji dysocjacyji w trakcie obserwacji określić można 

Potencjał kwantyzacyjny przed **"wystąpieniowym zdarzeniem relatywizacji"** 

### Zasada __Tetralogii Kontekstu__
 
---
-->
