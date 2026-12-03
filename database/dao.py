from mysql.connector import cursor

from database import DB_connect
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
        cursor = conn.cursor(dictionary=True)
        query = """SELECT id, nome, localita, attiva
                    FROM stazioni"""
        cursor.execute(query)

        result = []
        for row in cursor:
            stazione = Stazione(**row)
            result.append(stazione)

        return result

        conn.close()
        cursor.close()



    @staticmethod
    def read_tratta(year):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT id, id_stazione1, id_stazione2, anno
                    FROM tratta
                    WHERE anno <= %s"""
        cursor.execute(query,(year,))

        result = []
        for row in cursor:
            stazione = Tratta(**row)
            result.append(stazione)

        return result

        conn.close()
        cursor.close()








