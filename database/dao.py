from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_tratte():
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT * FROM Tratta  """
        try:
            cursor.execute(query)
            for row in cursor:
                tratta=Tratta(
                    id=row["id"],
                    id_stazione1=row["id_stazione1"],
                    id_stazione2=row["id_stazione2"],
                    distanza=row["distanza"],
                    tipo=row["tipo"],
                    durata=row["durata"],
                    anno=row["anno"],
                )
                result.append(tratta)
        except Exception as e:
            print(f"Errore durante la query get_tratte: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_stazioni():
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT * FROM stazione  """
        try:
            cursor.execute(query)
            for row in cursor:
                stazione = Stazione(
                    id=row["id"],
                    nome=row["nome"],
                    localita=row["localita"],
                    altitudine=row["altitudine"],
                    binari=row["binari"],
                    attiva=row["attiva"],
                )
                result.append(stazione)
        except Exception as e:
            print(f"Errore durante la query get_stazione: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result






