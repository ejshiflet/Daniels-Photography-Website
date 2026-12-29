import sqlite3

connection = sqlite3.connect('database.db')
cursor = connection.cursor()

#=============================portfolio images=============================#
portfolio_mocks = [
    ('',''),
    ('',''),
    ('','')

]


cursor.execute("DELETE FROM portfolio_images")
cursor.execute("UPDATE sqlite_sequence SET seq = 0 WHERE name = 'portfolio_images'")
cursor.executemany('INSERT INTO portfolio_images (image_name) VALUES (?)', portfolio_mocks)

#============================testimonial=============================#

testimonial_mocks = {
    

}


cursor.execute("DELETE FROM testimonial")
cursor.execute("UPDATE sqlite_sequence SET seq = 0 WHERE name = 'testimonial'")
cursor.executemany('INSERT INTO testmonial_images (image_name, client_name, client_testimonial) VALUES (?,?,?), testimonial_mocks')