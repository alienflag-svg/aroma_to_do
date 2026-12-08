--
-- File generated with SQLiteStudio v3.4.21 
--
-- Text encoding used: System
--
PRAGMA foreign_keys = off;
BEGIN TRANSACTION;

-- Table: users
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    login TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL
);




--
-- File generated with SQLiteStudio v3.4.21 
--
-- Text encoding used: System
--


-- Table: bases
CREATE TABLE IF NOT EXISTS "bases" (
	"id"	INTEGER NOT NULL UNIQUE,
	"name"	TEXT,
	PRIMARY KEY("id" AUTOINCREMENT)
);
INSERT INTO bases (id, name) VALUES (1, 'main');
INSERT INTO bases (id, name) VALUES (2, 'work');
INSERT INTO bases (id, name) VALUES (3, 'home');
INSERT INTO bases (id, name) VALUES (4, 'fun');
INSERT INTO bases (id, name) VALUES (5, 'pet');





--
-- File generated with SQLiteStudio v3.4.21 
--
-- Text encoding used: System
--


-- Table: todo
CREATE TABLE IF NOT EXISTS "todo" (
	"id"	INTEGER NOT NULL UNIQUE,
	"date"	TEXT,
	"content"	TEXT,
	"status"	INTEGER DEFAULT 0,
	"user"	TEXT,
	"base"	TEXT NOT NULL DEFAULT 'main',
	PRIMARY KEY("id" AUTOINCREMENT)
);

COMMIT TRANSACTION;
PRAGMA foreign_keys = on;

