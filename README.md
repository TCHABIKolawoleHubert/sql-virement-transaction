# Transaction SQL : un virement, tout ou rien

Démonstration pédagogique avec SQLite et Python : un virement est composé de deux
opérations (créditer, débiter). Une transaction garantit qu'elles réussissent
ensemble ou qu'aucune n'est enregistrée.

## Lancer le code
python sql_virement_transaction.py

Aucune installation nécessaire : seul le module `sqlite3` de la bibliothèque
standard de Python est utilisé.

## Ce que montre le script
- Un virement de 500 depuis un compte qui n'a que 100 est refusé (contrainte `CHECK`).
- L'opération déjà effectuée est annulée (ROLLBACK) : les soldes restent inchangés.
- Un virement valide est ensuite enregistré normalement (COMMIT).

## Limite
Illustration simplifiée, pas l'architecture réelle d'un système bancaire.
