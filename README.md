# Mini Scanner Réseau

Petit projet perso fait pendant l'été pour progresser en Python. Je me suis aidé d'un tuto pour démarrer, puis j'ai modifié des trucs moi-même.

## Ça fait quoi

Le script trouve les appareils connectés sur ton réseau (genre ton téléphone, ton PC, ta box...) et peut aussi checker si des ports sont ouverts sur chaque appareil trouvé.

## Comment l'utiliser

Faut juste Python 3 installé, rien d'autre.

```bash
python3 scanner_v2.py
```

Il te demande ensuite si tu veux aussi scanner les ports (répondre o ou n).

## Exemple

```
Mon ip locale est : 192.168.1.42
Je scanne le réseau 192.168.1.0/24 ...

Appareil trouvé : 192.168.1.1
Appareil trouvé : 192.168.1.15

Scan terminé, 2 appareil(s) trouvé(s)
```

## Limites

- C'est pas rapide, ça peut prendre 1-3 min pour scanner tout le réseau
- Marche pas si un appareil bloque les pings
- La liste de ports est fixe, faut la changer directement dans le code si tu veux tester autre chose

## Idées pour améliorer plus tard

- Rendre le scan plus rapide
- Récupérer l'adresse MAC pour savoir la marque de l'appareil
- Sauvegarder les résultats dans un fichier

## Attention

À utiliser que sur ton propre réseau.

## Auteur

Ulysse
