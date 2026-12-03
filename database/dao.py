
from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def read_stazioni():
        conn = DBConnect.get_connection()
        if conn is None:
            print("Errore: connessione al database non riuscita")
            return []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT id, nome, localita, attiva
                    FROM stazione"""
        result = []

        try:
            cursor.execute(query)
            for row in cursor:
                stazione = Stazione(**row)
                result.append(stazione)

        finally:
            cursor.close()
            conn.close()

        return result



    @staticmethod
    def read_tratta(year):
        conn = DBConnect.get_connection()
        if conn is None:
            print("Errore: connessione al database non riuscita")
            return []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT id, id_stazione1, id_stazione2, anno
                    FROM tratta
                    WHERE anno <= %s"""
        result = []

        try:
            cursor.execute(query,(year,))
            for row in cursor:
                tratta = Tratta(**row)
                result.append(tratta)

        finally:
            cursor.close()
            conn.close()

        return result








