CREATE TABLE IF NOT EXISTS Resturant (
    name TEXT,
    neighboorhood TEXT,
    cuisine TEXT,
    review REAL,
    price TEXT,
    health TEXT
);

INSERT INTO Resturant (name, neighboorhood, cuisine, review, price, health)
VALUES
("peter", "Brooklyn", "steak", "4.9","$$$$", "A"),
("Jongro", "Midtown", "Korean", "4.7","$$$", "A"),
("Pocha", "Midtown", "Pizza", "4.6","$$", "B"),
("Lighthouse", "Queens", "Chinese", "4.1","$", "C"),
("Minca", "Downtown", "American", "4.8","$$", "A"),
("Maria", "chinatown", "Chinese", "4.6","$$$$", "B"),
("dirtycandy", "uptown", "Italian", "4.5","$", "A"),
("Di Fara Pizza", "Brooklyn", "pizza", "3.9","$$$", "C"),
("Golden Unicorn", "uptown", "Italian", "4.2","$", "A");

SELECT DISTINCT neighboorhood
FROM Resturant;

SELECT DISTINCT cuisine
FROM Resturant