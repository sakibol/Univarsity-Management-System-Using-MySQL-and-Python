CREATE DATABASE UMS_Backup;

USE UMS_Backup;



CREATE TABLE Student(
	ID INT PRIMARY KEY,
    Name VARCHAR(50),
    Department VARCHAR(20) ,
    Email VARCHAR(30),
    Address varchar(20),
    Gender VARCHAR(20),
    DOB DATE
);

CREATE TABLE Course(
	CourseID INT PRIMARY KEY,
    CourseName VARCHAR(50),
    Credits INT 
);

CREATE TABLE Department (
	DepartmentID INT PRIMARY KEY,
    DepartmentName VARCHAR(50),
    HeadofDepartment VARCHAR(50)
);

CREATE TABLE Faculty (
	FacultyID INT PRIMARY KEY,
    Name VARCHAR(50),
    Email VARCHAR(50),
    Address VARCHAR(50),
    Gender VARCHAR(10),
    Joining_Date DATE,
    Salary INT,
    DepartmentID INT,
    FOREIGN KEY (DepartmentID) REFERENCES Department(DepartmentID)
);



CREATE TABLE Enrollment (
	EnrollmentID INT PRIMARY KEY,
    StudentID INT,
    CourseID INT,
    Grade VARCHAR(2),
    FOREIGN KEY (StudentID) REFERENCES Student(ID),
    FOREIGN KEY (CourseID) REFERENCES Course(CourseID)
);

CREATE TABLE Teacher (
    FacultyID INT,
    CourseID INT,
	FOREIGN KEY (FacultyID) REFERENCES Faculty(FacultyID),
    FOREIGN KEY (CourseID) REFERENCES Course(CourseID)
);

INSERT INTO Department (DepartmentID,DepartmentName,HeadofDepartment)
VALUES (301,"CSE","Professor Dr. Sheak Rashed Haider Noori"),
       (302,"SWE","Dr. Imran Mahmud"),
       (303,"BBA","Dr. Md. Azizur Rahman");
       



CREATE TABLE DeletedStudent (
    delID INT AUTO_INCREMENT PRIMARY KEY,
    ID VARCHAR(20),
    Name VARCHAR(100),
    Department VARCHAR(100),
    Email VARCHAR(100),
    Address VARCHAR(200),
    Gender VARCHAR(20),
    DOB DATE,
    DeletedAt DATETIME DEFAULT CURRENT_TIMESTAMP
);

DELIMITER $$

CREATE TRIGGER before_student_delete
BEFORE DELETE ON Student
FOR EACH ROW
BEGIN
    INSERT INTO DeletedStudent (ID, Name, Department, Email, Address, Gender, DOB)
    VALUES (OLD.ID, OLD.Name, OLD.Department, OLD.Email, OLD.Address, OLD.Gender, OLD.DOB);
END$$

DELIMITER ;


CREATE TABLE DeletedFaculty (
    delID INT AUTO_INCREMENT PRIMARY KEY,
    FacultyID INT,
    Name VARCHAR(100),
    Email VARCHAR(100),
    Address TEXT,
    Gender VARCHAR(10),
    Joining_Date DATE,
    Salary INT,
    DepartmentID INT,
    DeletedAt DATETIME DEFAULT CURRENT_TIMESTAMP
);

DELIMITER $$
CREATE TRIGGER after_faculty_delete
AFTER DELETE ON Faculty
FOR EACH ROW
BEGIN
    INSERT INTO DeletedFaculty 
    (FacultyID, Name, Email, Address, Gender, Joining_Date, Salary, DepartmentID)
    VALUES 
    (OLD.FacultyID, OLD.Name, OLD.Email, OLD.Address, OLD.Gender, OLD.Joining_Date, OLD.Salary, OLD.DepartmentID);
END$$
DELIMITER ;

CREATE TABLE DeletedDepartment (
  delID INT AUTO_INCREMENT PRIMARY KEY,
  DepartmentID INT,
  DepartmentName VARCHAR(100),
  HeadOfDepartment VARCHAR(100),
  DeletedAt DATETIME DEFAULT CURRENT_TIMESTAMP
);

DELIMITER $$
CREATE TRIGGER after_department_delete
AFTER DELETE ON Department
FOR EACH ROW
BEGIN
  INSERT INTO DeletedDepartment (DepartmentID, DepartmentName, HeadOfDepartment)
  VALUES (OLD.DepartmentID, OLD.DepartmentName, OLD.HeadofDepartment);
END$$
DELIMITER ;

CREATE TABLE DeletedEnrollment (
    delID INT AUTO_INCREMENT PRIMARY KEY,
    EnrollmentID INT,
    StudentID INT,
    CourseID INT,
    Grade VARCHAR(10),
    DeletedAt DATETIME DEFAULT CURRENT_TIMESTAMP
);

DELIMITER $$
CREATE TRIGGER after_enrollment_delete
AFTER DELETE ON Enrollment
FOR EACH ROW
BEGIN
    INSERT INTO DeletedEnrollment (EnrollmentID, StudentID, CourseID, Grade)
    VALUES (OLD.EnrollmentID, OLD.StudentID, OLD.CourseID, OLD.Grade);
END$$
DELIMITER ;

CREATE TABLE DeletedCourse (
    delID INT AUTO_INCREMENT PRIMARY KEY,
    CourseID INT,
    CourseName VARCHAR(255),
    Credits INT,
    DeletedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

DELIMITER $$
CREATE TRIGGER trg_after_delete_course
AFTER DELETE ON Course
FOR EACH ROW
BEGIN
    INSERT INTO DeletedCourse (CourseID, CourseName, Credits)
    VALUES (OLD.CourseID, OLD.CourseName, OLD.Credits);
END$$
DELIMITER ;


-- 1. Student Details with Department and enrolled course with grade
CREATE OR REPLACE VIEW view_student_course_details AS
SELECT 
    s.ID AS StudentID,
    s.Name AS StudentName,
    s.Department AS DepartmentName,
    c.CourseName,
    e.Grade
FROM Student s
JOIN Enrollment e ON s.ID = e.StudentID
JOIN Course c ON e.CourseID = c.CourseID;

-- 2. Faculty Details with Department
CREATE OR REPLACE VIEW view_faculty_department AS
SELECT 
    f.FacultyID,
    f.Name AS FacultyName,
    f.Email,
    f.Address,
    f.Gender,
    f.Joining_Date,
    f.Salary,
    d.DepartmentName
FROM Faculty f
JOIN Department d ON f.DepartmentID = d.DepartmentID;

-- 3. Deleted Records Summary
CREATE OR REPLACE VIEW view_deleted_summary AS
SELECT 'Student' AS Entity, COUNT(*) AS DeletedCount FROM DeletedStudent
UNION ALL
SELECT 'Faculty', COUNT(*) FROM DeletedFaculty
UNION ALL
SELECT 'Course', COUNT(*) FROM DeletedCourse
UNION ALL
SELECT 'Department', COUNT(*) FROM DeletedDepartment
UNION ALL
SELECT 'Enrollment', COUNT(*) FROM DeletedEnrollment;

-- 4. Student Grades Per Department
CREATE OR REPLACE VIEW view_student_grades_per_dept AS
SELECT 
    s.Department AS DepartmentName,
    s.ID AS StudentID,
    s.Name AS StudentName,
    c.CourseName,
    e.Grade
FROM Student s
JOIN Enrollment e ON s.ID = e.StudentID
JOIN Course c ON e.CourseID = c.CourseID
ORDER BY s.Department, s.Name;

-- 5. Faculty Course Load
CREATE OR REPLACE VIEW view_faculty_course_load AS
SELECT 
    f.FacultyID,
    f.Name AS FacultyName,
    c.CourseName
FROM Faculty f
JOIN Teacher t ON f.FacultyID = t.FacultyID
JOIN Course c ON t.CourseID = c.CourseID
ORDER BY f.Name;

-- 6. Department-wise & Gender-wise Student Summary
CREATE OR REPLACE VIEW view_department_gender_summary AS
SELECT 
    Department,
    Gender,
    COUNT(*) AS StudentCount
FROM Student
GROUP BY Department, Gender
ORDER BY Department, Gender;

-- 7. Department wise faculty experiecne 
CREATE VIEW FacultyExperienceWithDept AS
SELECT 
    f.FacultyID,
    f.Name,
    d.DepartmentName,
    f.Joining_Date,
    TIMESTAMPDIFF(YEAR, f.Joining_Date, CURDATE()) AS YearsOfExperience
FROM 
    Faculty f
JOIN 
    Department d ON f.DepartmentID = d.DepartmentID;

