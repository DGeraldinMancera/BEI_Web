SET NAMES utf8mb4;
SET time_zone = '+00:00';

CREATE TABLE IF NOT EXISTS sections (
    slug VARCHAR(40) NOT NULL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    sort_order TINYINT UNSIGNED NOT NULL,
    UNIQUE KEY uq_sections_order (sort_order)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS courses (
    id INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    level_group VARCHAR(60) NOT NULL,
    sort_order SMALLINT UNSIGNED NOT NULL,
    UNIQUE KEY uq_courses_name (name),
    UNIQUE KEY uq_courses_order (sort_order)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS schedules (
    id INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    course_name VARCHAR(120) NOT NULL,
    days_and_times VARCHAR(500) NOT NULL,
    source_year SMALLINT UNSIGNED NOT NULL DEFAULT 2027,
    UNIQUE KEY uq_schedule_course_year (course_name, source_year)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS learning_resources (
    id INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(180) NOT NULL,
    description VARCHAR(500) NOT NULL,
    UNIQUE KEY uq_learning_resources_name (name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO sections (slug, name, sort_order) VALUES
    ('quienes-somos', 'Quienes Somos', 1),
    ('cursos', 'Cursos', 2),
    ('instituto', 'Instituto', 3),
    ('recursos', 'Recursos', 4),
    ('metodologia', 'Metodología', 5),
    ('inscripciones', 'Inscripciones', 6),
    ('contactenos', 'Contáctenos', 7),
    ('examenes', 'Exámenes', 8),
    ('horarios', 'Horarios', 9)
ON DUPLICATE KEY UPDATE name = VALUES(name), sort_order = VALUES(sort_order);

INSERT INTO courses (name, level_group, sort_order) VALUES
    ('Preparatory', 'Niños y preadolescentes', 1),
    ('Kids 1', 'Niños y preadolescentes', 2),
    ('Kids 2', 'Niños y preadolescentes', 3),
    ('Kids 3', 'Niños y preadolescentes', 4),
    ('Pre Teens', 'Niños y preadolescentes', 5),
    ('1st. Adolescents', 'Adolescentes', 6),
    ('2nd. Adolescents', 'Adolescentes', 7),
    ('3rd. Adolescents', 'Adolescentes', 8),
    ('4th. Adolescents', 'Adolescentes', 9),
    ('Adults 1', 'Adultos', 10),
    ('Adults 2', 'Adultos', 11),
    ('Adults 3', 'Adultos', 12),
    ('Adults 4', 'Adultos', 13),
    ('5th. Adults', 'Adultos', 14),
    ('6th. Adults', 'Adultos', 15),
    ('F.C.E.', 'Preparación internacional', 16),
    ('C.A.E.', 'Preparación internacional', 17),
    ('Proficiency (C.P.E.)', 'Preparación internacional', 18),
    ('Examen Internacional', 'Preparación internacional', 19)
ON DUPLICATE KEY UPDATE level_group = VALUES(level_group), sort_order = VALUES(sort_order);

INSERT INTO schedules (course_name, days_and_times, source_year) VALUES
    ('Starters', 'Lunes y miércoles: 18:00 y 19:00', 2027),
    ('Kids 1', 'Lunes y miércoles: 18:00; martes y jueves: 18:00', 2027),
    ('Kids 2', 'Lunes y miércoles: 16:00; martes y jueves: 16:00, 17:00 y 18:00', 2027),
    ('Kids 3', 'Lunes y miércoles: 17:00 y 19:00', 2027),
    ('1st Adolescents', 'Lunes y miércoles: 16:00 y 17:00; martes y jueves: 16:00, 18:00 y 19:00', 2027),
    ('2nd Adolescents', 'Martes y jueves: 17:00 y 19:00', 2027),
    ('3rd Adolescents', 'Lunes y miércoles: 17:00 y 18:00; martes y jueves: 17:00 y 19:00', 2027),
    ('4th Adolescents', 'Lunes y miércoles: 16:00 y 17:00; martes y jueves: 17:00 y 18:00', 2027),
    ('5th Adolescents', 'Lunes y miércoles: 19:00; martes y jueves: 19:00; Sample Test virtual: viernes 19:00', 2027),
    ('6th Adolescents', 'Martes y jueves: 16:00; Sample Test virtual: viernes 18:00', 2027),
    ('FCE', 'Lunes: 19:00; Sample Test virtual: viernes 18:00', 2027),
    ('Seniors / Adultos', 'Clases online una vez por semana, de 1 hora y 30 minutos. El día depende del nivel.', 2027),
    ('Workshop', 'Taller de recuperación de clases: miércoles a las 19:00', 2027)
ON DUPLICATE KEY UPDATE days_and_times = VALUES(days_and_times);

INSERT INTO learning_resources (name, description) VALUES
    ('Gramática, audio y video', 'Practicamos gramática y usamos audio y video en nuestras clases.'),
    ('Booklets y libros propios', 'Material de ediciones recientes y ejercitación de estructuras y gramática.'),
    ('Readers', 'Novelas y cuentos adaptados al vocabulario aprendido, desde 1st. Children.'),
    ('Material de preparación Cambridge', 'Material actualizado para practicar el formato de los exámenes.'),
    ('Plataforma Edmodo', 'Usamos esta plataforma virtual para acompañar las clases y el seguimiento.')
ON DUPLICATE KEY UPDATE description = VALUES(description);
