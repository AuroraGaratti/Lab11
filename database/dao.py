from database.DB_connect import DBConnect
from model.stazione import Stazione

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def get_all_stazioni():
        cnx = DBConnect.get_connection()
        result = {}
        if cnx is None:
            print("Connessione fallita")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = """SELECT * FROM stazione"""
        cursor.execute(query)

        for row in cursor:
            result[row["id"]] = Stazione(**row)

        cursor.close()
        cnx.close()
        return result

    @staticmethod
    def get_tratte_fino_a(anno):
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Connessione fallita")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = """SELECT * FROM tratta WHERE anno <= %s"""
        cursor.execute(query, (anno,))

        for row in cursor:
            result.append((row["id_stazione1"], row["id_stazione2"]))

        cursor.close()
        cnx.close()
        return result



