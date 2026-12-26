import pymupdf

doc = pymupdf.open()

page = doc.new_page()

page.insert_text(
    (72, 72),
    "RESUME\n\nName: Alex Morgan\n\nEducation: B.Tech Computer Science\n\nSkills: Python, Java, C++, SQL\n\nProjects: Student Management System"
)

doc.save("sample_resume.pdf")
doc.close()

print("Sample resume created successfully!")