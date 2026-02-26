## 📚 AlgoNum - Architecture Modulaire

Tous les chapitres ont été restructurés avec une architecture **modulaire et interactive**.

### 🗂️ Structure des Chapitres

Chaque chapitre suit la même architecture :

```
ChapX/
├── methods/          # Tous les fichiers de méthodes
│   ├── __init__.py  # Exports des méthodes
│   ├── method1.py   # Implémentation de chaque méthode
│   ├── method2.py
│   └── ...
└── main.py          # Interface interactive
```

---

## 📖 Guide d'utilisation

### **Chapitre 2 : Résolution des Équations Non Linéaires**

```bash
cd Chap2
python main.py
```

**Fonctionnalités :**
- ✅ Choix de fonction (prédéfinies ou personnalisées)
- ✅ Menu des 5 méthodes (balayage, dichotomie, Newton, sécante, interpolation linéaire)
- ✅ Comparaison complète des méthodes

**Modules disponibles :**
- `methods/balayage.py` → Séparation des racines
- `methods/dichotomie.py` → Bisection
- `methods/newton_raphson.py` → Newton-Raphson
- `methods/secante.py` → Méthode de la sécante
- `methods/interpolation_lineaire.py` → Fausse position

---

### **Chapitre 3 : Résolution des Systèmes Linéaires**

```bash
cd Chap3
python main.py
```

**Fonctionnalités :**
- ✅ Entrée de matrice A et vecteur b (ou matrices prédéfinies)
- ✅ 7 méthodes (directes et itératives)
- ✅ Comparaison complète

**Modules disponibles :**
- `methods/gauss_pivot_partiel.py` → Elimination Gaussienne (pivot partiel)
- `methods/gauss_pivot_total.py` → Elimination Gaussienne (pivot total)
- `methods/doolittle.py` → Décomposition LU Doolittle
- `methods/crout.py` → Décomposition LU Crout
- `methods/cholesky.py` → Décomposition Cholesky
- `methods/jacobi.py` → Méthode itérative de Jacobi
- `methods/gauss_seidel.py` → Méthode de Gauss-Seidel

---

### **Chapitre 4 : Interpolation et Approximation**

```bash
cd Chap4
python main.py
```

**Fonctionnalités :**
- ✅ Entrée de points de données (ou données du cours)
- ✅ 3 méthodes d'interpolation/approximation
- ✅ Affichage des polynômes trouvés

**Modules disponibles :**
- `methods/lagrange.py` → Interpolation de Lagrange
- `methods/newton.py` → Interpolation de Newton
- `methods/moindres_carres.py` → Approximation polynomiale
- `methods/helpers.py` → Formatage des polynômes

---

### **Chapitre 5 : Équations Différentielles Ordinaires**

```bash
cd Chap5
python main.py
```

**Fonctionnalités :**
- ✅ Choix d'EDO (prédéfinie ou personnalisée)
- ✅ 4 méthodes numériques
- ✅ Comparaison avec solution exacte (si disponible)

**Modules disponibles :**
- `methods/euler.py` → Méthode d'Euler
- `methods/heun.py` → Méthode de Heun (RK2)
- `methods/point_milieu.py` → Méthode du point milieu (RK2)
- `methods/rk4.py` → Runge-Kutta d'ordre 4

---

### **Chapitre 6 : Intégration Numérique**

```bash
cd Chap6
python main.py
```

**Fonctionnalités :**
- ✅ Choix de fonction à intégrer
- ✅ 6 méthodes (rectangles, trapèzes, Simpson)
- ✅ Comparaison avec valeur analytique

**Modules disponibles :**
- `methods/rectangles.py` → Méthode des rectangles (gauche, droite, milieu)
- `methods/trapeze.py` → Méthode des trapèzes
- `methods/simpson_1_3.py` → Simpson 1/3
- `methods/simpson_3_8.py` → Simpson 3/8

---

## 🎯 Avantages de la nouvelle architecture

✅ **Modularité** : Chaque méthode est dans son propre fichier  
✅ **Réutilisabilité** : Les modules peuvent être importés indépendamment  
✅ **Interactivité** : Les mains.py offrent menus et comparaisons  
✅ **Flexibilité** : Support des entrées personnalisées de l'utilisateur  
✅ **Clarté** : Code bien organisé et facile à naviguer  

---

## 📝 Exemple d'utilisation

### Importer une méthode directement en Python :

```python
from Chap2.methods import methode_dichotomie
import math

f = lambda x: math.exp(x) * math.sin(x) - 1
racine, iters = methode_dichotomie(f, 0, 1)
print(f"Racine: {racine:.6f} en {iters} itérations")
```

### Utiliser un main.py :

```bash
$ python Chap2/main.py

======================================================================
CHAPITRE II : RÉSOLUTION DES ÉQUATIONS NON LINÉAIRES
======================================================================

Choisissez une fonction ou entrez la vôtre :

1. f(x) = exp(x)*sin(x) - 1  (défaut : exemple du cours)
2. f(x) = x^3 - 2
3. f(x) = x^2 - 4
4. f(x) = cos(x) - x
5. f(x) = exp(x) - 2*x - 1
6. Entrer votre propre fonction

Choisissez une option (1-6) : 1
...
```

---

## 🔍 Fichier à examine

- [Chap2/main.py](Chap2/main.py) - Exemple complet d'interface interactive
- [Chap3/methods/](Chap3/methods/) - Structure típica des modules

Tous les chapitres suivent le même pattern!

---

**Architecture créée le 26 février 2026** ✨
