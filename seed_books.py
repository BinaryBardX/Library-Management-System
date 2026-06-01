import sqlite3


books = [

# ---------------- AI / ML ----------------
(1, "Artificial Intelligence: A Modern Approach", "Stuart Russell", "AI/ML"),
(2, "Deep Learning", "Ian Goodfellow", "AI/ML"),
(3, "Hands-On Machine Learning", "Aurelien Geron", "AI/ML"),
(4, "Pattern Recognition and Machine Learning", "Christopher Bishop", "AI/ML"),
(5, "Machine Learning", "Tom Mitchell", "AI/ML"),
(6, "Reinforcement Learning", "Richard Sutton", "AI/ML"),
(7, "Deep Reinforcement Learning", "Pieter Abbeel", "AI/ML"),
(8, "Neural Networks and Deep Learning", "Michael Nielsen", "AI/ML"),
(9, "Probabilistic Graphical Models", "Daphne Koller", "AI/ML"),
(10, "Computer Vision", "Richard Szeliski", "AI/ML"),
(11, "Speech and Language Processing", "Daniel Jurafsky", "AI/ML"),
(12, "Practical Deep Learning", "Ronald Kneusel", "AI/ML"),
(13, "AI for Everyone", "Andrew Ng", "AI/ML"),
(14, "Machine Learning Engineering", "Andriy Burkov", "AI/ML"),
(15, "Natural Language Processing", "Jacob Eisenstein", "AI/ML"),
(16, "Generative Deep Learning", "David Foster", "AI/ML"),
(17, "Applied Artificial Intelligence", "Mariya Yao", "AI/ML"),
(18, "Python Machine Learning", "Sebastian Raschka", "AI/ML"),
(19, "Data Mining Concepts", "Jiawei Han", "AI/ML"),
(20, "Deep Learning with Python", "Francois Chollet", "AI/ML"),

# ---------------- Programming ----------------
(21, "Clean Code", "Robert Martin", "Programming"),
(22, "The Pragmatic Programmer", "Andrew Hunt", "Programming"),
(23, "Effective C++", "Scott Meyers", "Programming"),
(24, "Programming Principles and Practice", "Bjarne Stroustrup", "Programming"),
(25, "Head First Java", "Kathy Sierra", "Programming"),
(26, "Think Python", "Allen Downey", "Programming"),
(27, "Python Crash Course", "Eric Matthes", "Programming"),
(28, "Java Complete Reference", "Herbert Schildt", "Programming"),
(29, "Effective Java", "Joshua Bloch", "Programming"),
(30, "C Programming Language", "Dennis Ritchie", "Programming"),
(31, "Code Complete", "Steve McConnell", "Programming"),
(32, "Refactoring", "Martin Fowler", "Programming"),
(33, "Design Patterns", "GoF", "Programming"),
(34, "Programming Pearls", "Jon Bentley", "Programming"),
(35, "Modern C++ Design", "Andrei Alexandrescu", "Programming"),
(36, "Fluent Python", "Luciano Ramalho", "Programming"),
(37, "Algorithms in C++", "Robert Sedgewick", "Programming"),
(38, "Cracking the Coding Interview", "Gayle McDowell", "Programming"),
(39, "Competitive Programming", "Steven Halim", "Programming"),
(40, "Introduction to Python", "Bill Lubanovic", "Programming"),

# ---------------- CSE ----------------
(41, "Introduction to Algorithms", "Thomas Cormen", "CSE"),
(42, "Operating System Concepts", "Silberschatz", "CSE"),
(43, "Computer Networks", "Andrew Tanenbaum", "CSE"),
(44, "Database System Concepts", "Korth", "CSE"),
(45, "Computer Organization and Design", "David Patterson", "CSE"),
(46, "Modern Operating Systems", "Andrew Tanenbaum", "CSE"),
(47, "Data Structures and Algorithms", "Mark Allen Weiss", "CSE"),
(48, "Compiler Design", "Alfred Aho", "CSE"),
(49, "Distributed Systems", "George Coulouris", "CSE"),
(50, "Software Engineering", "Ian Sommerville", "CSE"),
(51, "Computer Architecture", "Morris Mano", "CSE"),
(52, "Theory of Computation", "Michael Sipser", "CSE"),
(53, "Cryptography and Network Security", "William Stallings", "CSE"),
(54, "Cloud Computing", "Rajkumar Buyya", "CSE"),
(55, "Web Technologies", "Jeffrey Jackson", "CSE"),
(56, "Database Management Systems", "Raghu Ramakrishnan", "CSE"),
(57, "Advanced Computer Architecture", "Kai Hwang", "CSE"),
(58, "Unix Concepts and Applications", "Sumitabha Das", "CSE"),
(59, "Network Security Essentials", "William Stallings", "CSE"),
(60, "Object Oriented Programming", "Timothy Budd", "CSE"),

# ---------------- Electronics ----------------
(61, "Microelectronic Circuits", "Sedra Smith", "Electronics"),
(62, "Electronic Devices and Circuit Theory", "Boylestad", "Electronics"),
(63, "Digital Design", "Morris Mano", "Electronics"),
(64, "CMOS VLSI Design", "Neil Weste", "Electronics"),
(65, "Integrated Electronics", "Millman Halkias", "Electronics"),
(66, "Digital Signal Processing", "Oppenheim", "Electronics"),
(67, "Signals and Systems", "Alan Oppenheim", "Electronics"),
(68, "Microprocessors and Interfacing", "Douglas Hall", "Electronics"),
(69, "Linear Integrated Circuits", "D Roy Choudhury", "Electronics"),
(70, "Electronic Communication Systems", "Kennedy", "Electronics"),
(71, "VLSI Design", "Pucknell", "Electronics"),
(72, "Analog Electronics", "Lal Kishore", "Electronics"),
(73, "Semiconductor Devices", "Donald Neamen", "Electronics"),
(74, "Embedded Systems", "Raj Kamal", "Electronics"),
(75, "RF Circuit Design", "Christopher Bowick", "Electronics"),
(76, "FPGA Prototyping", "Pong Chu", "Electronics"),
(77, "Communication Systems", "Simon Haykin", "Electronics"),
(78, "Control Electronics", "Benjamin Kuo", "Electronics"),
(79, "Digital Electronics", "S Salivahanan", "Electronics"),
(80, "Modern Electronic Instrumentation", "Helfrick", "Electronics"),

# ---------------- Electrical ----------------
(81, "Power System Analysis", "Hadi Saadat", "Electrical"),
(82, "Electrical Machines", "Nagrath Kothari", "Electrical"),
(83, "Power Electronics", "P S Bimbhra", "Electrical"),
(84, "Control Systems Engineering", "Norman Nise", "Electrical"),
(85, "Electrical Technology", "B L Theraja", "Electrical"),
(86, "Modern Power Systems", "D P Kothari", "Electrical"),
(87, "Power Generation Operation and Control", "Wood Wollenberg", "Electrical"),
(88, "Electric Machinery Fundamentals", "Stephen Chapman", "Electrical"),
(89, "Network Analysis", "M E Van Valkenburg", "Electrical"),
(90, "Switchgear and Protection", "Sunil Rao", "Electrical"),
(91, "Power System Protection", "Badri Ram", "Electrical"),
(92, "High Voltage Engineering", "Rakesh Ranjan", "Electrical"),
(93, "Electrical Measurements", "A K Sawhney", "Electrical"),
(94, "Renewable Energy Systems", "G N Tiwari", "Electrical"),
(95, "Smart Grid Technology", "Janaka Ekanayake", "Electrical"),
(96, "Energy Conversion Systems", "Rakosh Das Begamudre", "Electrical"),
(97, "Industrial Drives", "G K Dubey", "Electrical"),
(98, "Electrical Circuit Analysis", "Schaum Series", "Electrical"),
(99, "Utilization of Electrical Energy", "R K Rajput", "Electrical"),
(100, "Transmission and Distribution", "S Rao", "Electrical")
]

if __name__ == "__main__":

        conn = sqlite3.connect("library.db")
        cur = conn.cursor()
        # 🔥 reset table
        cur.execute("DELETE FROM books")


        for id, title, author, genre in books:
            cur.execute(
                """
                INSERT INTO books
                (id, title, author, genre, available, borrowed_by)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (id, title, author, genre, 1, None)
            )

        conn.commit()
        conn.close()

        print(f"{len(books)} books inserted successfully!")