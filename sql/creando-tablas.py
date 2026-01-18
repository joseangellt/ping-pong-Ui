import sqlite3

con = sqlite3.connect("sql/pingpongs.db")

cursor = con.cursor()
cursor.execute(
    """
    CREATE TABLE if not exists TORNEO_EN_CURSO
    (idTorneo PRIMARY KEY, idJugador INT, nombreJugador VARCHAR(20),
      posicionEnTorneo VARCHAR(20));

    /*CREATE TABLE if not exists RANKING_JUGADORES
    (idJugador INT PRIMARY KEY, nombreJugador VARCHAR(20), torneosGanados INT);*/

    """
)
con.commit()
con.close()
