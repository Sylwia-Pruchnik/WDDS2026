# Zaliczenie zajęć Wprowadzenie do data science

**Autor**: Sylwia Pruchnik

Repozytorium zawiera moduł zgodnie z wymaganiami projektu zaliczeniowego.
Moduł stanowi pojedynczą klasę `Dataset` (plik `dataset.py`) która dostarcza metody realizujące wszystkie wskazane funkcjonalności.


## Dataset

Implementacja przygotowana na podstawie datasetu `iris.csv` pobranego ze strony https://archive.ics.uci.edu/dataset/53/iris.


## Przykład użycia

1. Uruchomienie środowiska python
2. Import modułu 

```python
from dataset import DataSet
````

3. Stworznie instancji klasy Dataset, i wykonywanie operacji

```python
kwiatki=DataSet()
kwiatki.wczytaj_dane('iris.csv', False)
kwiatki.wypisz_etykiety()
kwiatki.wypisz_dataset()
kwiatki.podziel_dataset(10,20,70)
kwiatki.wypisz_klasy_decyzyjne()
kwiatki.wypisz_dataset_klasy("Iris-versicolor")
```

