
import sqlite3

con = sqlite3.connect(":memory:")
con.execute("""CREATE TABLE comptes (
    id INTEGER PRIMARY KEY,
    titulaire TEXT NOT NULL,
    solde REAL NOT NULL CHECK (solde >= 0)   -- la base refuse un solde négatif
)""")
con.executemany("INSERT INTO comptes VALUES (?, ?, ?)",
                [(1, "Kolawolé", 100.0), (2, "Hubert", 50.0)])
con.commit()


def virement(con, source, dest, montant):
    """On crédite d'abord le destinataire, puis on débite l'expéditeur :
    si le débit échoue, le crédit déjà fait doit être annulé (atomicité)."""
    try:
        with con:  # une transaction : COMMIT si tout passe, ROLLBACK sinon
            con.execute("UPDATE comptes SET solde = solde + ? WHERE id = ?", (montant, dest))
            con.execute("UPDATE comptes SET solde = solde - ? WHERE id = ?", (montant, source))
        print(f"Virement de {montant} accepté")
    except sqlite3.IntegrityError:
        print(f"Virement de {montant} refusé : solde insuffisant, tout est annulé")


def afficher(con, titre):
    print(titre)
    for ligne in con.execute("SELECT titulaire, solde FROM comptes ORDER BY id"):
        print("  ", ligne)


afficher(con, "Avant :")
virement(con, 1, 2, 500)                      # impossible : Kolawolé n'a que 100
afficher(con, "Après le virement refusé (rien n'a bougé) :")
virement(con, 1, 2, 30)                       # valide
afficher(con, "Après le virement valide :")