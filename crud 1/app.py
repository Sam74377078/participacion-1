import sqlite3

# Conexión a la base de datos
conn = sqlite3.connect("instituto.db")

conn.execute("PRAGMA foreign_keys = ON")

# TABLAS

conn.execute("""
CREATE TABLE IF NOT EXISTS cursos (
    id INTEGER PRIMARY KEY,
    descripcion TEXT,
    horas INTEGER NOT NULL
)
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS estudiantes (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    apellido TEXT NOT NULL,
    fecha_nacimiento TEXT NOT NULL
)
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS inscripciones (
    id INTEGER PRIMARY KEY,
    fecha_inscripcion TEXT NOT NULL,
    curso_id INTEGER NOT NULL,
    estudiante_id INTEGER NOT NULL,
    FOREIGN KEY (curso_id) REFERENCES cursos(id),
    FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id)
)
""")

# INSERTAR DATOS

# Cursos
conn.execute("""
INSERT INTO cursos (descripcion, horas)
VALUES ('Programación Python', 40)
""")

conn.execute("""
INSERT INTO cursos (descripcion, horas)
VALUES ('Base de Datos', 60)
""")

# Estudiantes
conn.execute("""
INSERT INTO estudiantes (nombre, apellido, fecha_nacimiento)
VALUES ('Pepito', 'Grillo', '2000-05-05')
""")

conn.execute("""
INSERT INTO estudiantes (nombre, apellido, fecha_nacimiento)
VALUES ('Anahi', 'Pereza', '1999-08-11')
""")

# Inscripciones 
conn.execute("""
INSERT INTO inscripciones (fecha_inscripcion, curso_id, estudiante_id)
VALUES ('2024-03-06', 1, 1)
""")

conn.execute("""
INSERT INTO inscripciones (fecha_inscripcion, curso_id, estudiante_id)
VALUES ('2024-07-02', 2, 2)
""")

conn.commit()

# CONSULTAS

print("\nCURSOS:")
cursor = conn.execute("SELECT * FROM cursos")
for fila in cursor:
    print(fila)

print("\nESTUDIANTES:")
cursor = conn.execute("SELECT * FROM estudiantes")
for fila in cursor:
    print(fila)

print("\nINSCRIPCIONES:")
cursor = conn.execute("SELECT * FROM inscripciones")
for fila in cursor:
    print(fila)

# CONSULTA CON JOIN 

print("\nDETALLE DE INSCRIPCIONES:")
cursor = conn.execute("""
SELECT e.nombre, e.apellido, c.descripcion, i.fecha_inscripcion
FROM inscripciones i
JOIN estudiantes e ON i.estudiante_id = e.id
JOIN cursos c ON i.curso_id = c.id
""")

for fila in cursor:
    print(fila)

conn.close()