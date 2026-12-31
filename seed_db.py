import sqlite3

connection = sqlite3.connect('database.db')
cursor = connection.cursor()

#=============================portfolio images=============================#
homepage_mocks = [
    ('IMG_1504.jpg',),
    ('edit 1.jpg',),
]


cursor.execute("DELETE FROM homepage_carousel_images")
cursor.execute("UPDATE sqlite_sequence SET seq = 0 WHERE name = 'homepage_carousel_images'")
cursor.executemany('INSERT INTO homepage_carousel_images (image_name) VALUES (?)', homepage_mocks)
#=============================portfolio images=============================#
portfolio_mocks = [
    ('edit 1.jpg', 'Portraits'),
    ('IMG_0716.jpg', 'Portraits'),
    ('IMG_1504.jpg', 'Portraits'),
    ('IMG_1755.jpg', 'Portraits'),
    ('IMG_1765.jpg', 'Portraits'),
    ('IMG_2354.jpg', 'Portraits'),
    ('IMG_2756.jpg', 'Portraits'),
    ('IMG_3144.jpg', 'Portraits'),
    ('IMG_3172.jpg', 'Portraits'),
    ('photo_001.jpg', 'Lifestyle'),
    ('photo_002.jpg', 'Lifestyle'),
    ('photo_003.jpg', 'Lifestyle'),
    ('photo_004.jpg', 'Lifestyle'),
    ('photo_005.jpg', 'Lifestyle'),
    ('photo_006.jpg', 'Lifestyle'),
    ('photo_007.jpg', 'Lifestyle'),
    ('photo_008.jpg', 'Lifestyle'),
    ('photo_009.jpg', 'Lifestyle'),
    ('photo_010.jpg', 'Lifestyle'),
    ('photo_011.jpg', 'Lifestyle'),
    ('photo_012.jpg', 'Lifestyle'),
]



cursor.execute("DELETE FROM portfolio_images")
cursor.execute("UPDATE sqlite_sequence SET seq = 0 WHERE name = 'portfolio_images'")
cursor.executemany('INSERT INTO portfolio_images (image_filename, category) VALUES (?, ?)', portfolio_mocks)

#============================testimonial=============================#
"""
testimonial_mocks = [
    

]


cursor.execute("DELETE FROM testimonials")
cursor.execute("UPDATE sqlite_sequence SET seq = 0 WHERE name = 'testimonial'")
cursor.executemany('INSERT INTO testmonial_images (image_name, client_name, client_testimonial) VALUES (?,?,?), testimonial_mocks')
"""
#======================================================================#\

connection.commit()
connection.close()
print("Database successfully seeded!")