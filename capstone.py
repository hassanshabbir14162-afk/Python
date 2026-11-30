CREATE TABLE IF NOT EXISTS Salesman(
    Salesman_id TEXT PRIMARY KEY,
    name TEXT,
    city TEXT,
    Commission TEXT
);

INSERT INTO Salesman(Salesman_id,name,city,Comission)
VALUES
("5001", "James Hoog", "New York", "0.15"),
("5002", "Nail Knite", "Paris", "0.13"),
("5003", "Pit Alex", "London", "0.11"),
("5004", "MC Lyon", "Paris", "0.14"),
("5005", "Paul Adam", "Rome", "0.13"),
("5006", "Laurson Hen", "San Josee", "0.12");

CREATE TABLE IF NOT EXISTS Customer(
    Customer_id TEXT ,
    cust_name TEXT PRIMARY KEY,
    city TEXT,
    grade TEXT,
    Salesman_id
);
INSERT INTO Custo(customer_id,cust_name,city,grade,Salesman_id)
VALUES
("3002","nick rimando","New York","100","5001"),
("3007","brad davis","New York","200","5001"),
("3005","graham zusi","California","200","5002"),
("3008","nick julian green","London","300","5002"),
("3004","fabian johnson","Paris","300","5006"),
("3009","geoff cameroon","berlin","100","5003"),
("3003","jozy altidor","moscow","200","5007"),
("3001","brad guzan","london","","5005");

