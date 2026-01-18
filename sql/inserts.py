import sqlite3


def insertar_jugadores(idTorneo, idJugador, nombreJugador):
    with sqlite3.connect("sql/pingpongs.db") as con:
        cursor = con.cursor()
        cursor.execute(
            "insert into TORNEO_EN_CURSO values(?, ?, ?)", (
                idTorneo, idJugador, nombreJugador)
        )
