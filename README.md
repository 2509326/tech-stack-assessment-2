# Student Information
Name: Manoj Kumar Thapa
Module: COM4113 – Tech Stack
Module Leader: Dr Yashar Baradaranshokouhi

#  Skill Swap Hub
Skill Swap Hub is a full-stack web application that allows users to distribute, learn about, and engage with learning materials and AI tools. The platform converts a front-end interface that is static into a dynamic system, consisting of integrating both the backend logic and the persistent data storage.

The application illustrates the major principles of contemporary web development, such as authentication, database management, RESTful API, and the system of user interaction.

A full-stack application comprises of a frontend, a backend and a database that collaborate to process and store user requests and data more effectively.

# GOALS
The main goal of this project is to develop a Community Skill Swap Hub that allows users to:
- Register and authenticate securely 
- Create and manage user profiles 
- Share learning resources 
- Explore AI tools 
- Search and filter content 
- Interact through upvotes and comments 

# Tech Stack
Layer	          Technology
Frontend-	      HTML, CSS, JavaScript
Backend-          Flask (Python)
Database-	      MongoDB
Authentication-	  Flask Sessions & Werkzeug
Version Control-  Git & GitHub

# Installation & Setup
Clone the repository:
git clone https://github.com/2509326/tech-stack-assessment-2.git
cd skill-swap-hub
Install dependencies:
pip install -r requirements.txt
Run the application:
python app.py
Open in browser:
http://127.0.0.1:5000

#  Version Control
The project uses Git and GitHub for version control.
- Frequent commits were made to track progress 
- Features were developed incrementally 
- Repository link: https://github.com/2509326/tech-stack-assessment-2.git

# System Architecture
The application follows a three-tier architecture:
Frontend (HTML, CSS, JS)
       
Backend (Flask – API & Logic)
       
Database (MongoDB) 

Explanation:
- Frontend handles UI and interaction 
- Backend processes requests and business logic 
- Database stores persistent data 

# Database Design (NoSQL – MongoDB)
MongoDB stores data in flexible JSON-like documents, making it suitable for dynamic applications .

 Users Collection
-	id 
-	first name 
-	last name 
-	email 
-	password (hashed) 
-	age 
-	gender 
-	pronouns 
-	hobbies 
-	profile image 

 Resources Collection
-	_id 
-	title 
-	description 
-   category 
-	link 
-	user_id  

 AI Tools Collection
-	id 
-   tool title 
-	description 
-	link 

# Features Implemented
 Authentication System
-	User registration 
-	Secure login 
-	Password hashing 
-	Session management 
-	Protected routes 

 User Profiles
-	Create/update profile 
-	Add hobbies 
-	Upload profile image 

 Resource Sharing
-	Add resources 
-	View all resources 
-	Category filtering 
-	Dynamic loading 

 Search Functionality
-	Keyword search 
-	Database query matching 

 AI Tools Feature
-	Add AI tools 
-	Upvote and comment 
-	Explore learning tools 

 Contact System
- Users can send messages  
- Messages stored with timestamp  

 Frontend
- Responsive UI  
- Dynamic navbar (login/logout/profile)  
- Personalized homepage  
- Smooth animations  

# Server-Side Validation & Error Handling
-	Required fields validation 
-	Input sanitisation 
-	Custom error pages: 
	404 (Not Found) 
	500 (Server Error)

# Security Implementation
-	Password hashing using Werkzeug 
-	Session-based authentication 
-	Route protection 
-	Input validation 
 Additional Measures:
-	Prevention of duplicate actions 
-	Secure handling of user data 

# Risk Assessment
- Risk	              Impact	         Mitigation
Invalid user input	  Data corruption	Validation checks
Database failure	  App crash	       Error handling
Data leakage	      Security issue   Password hashing
Unauthorized access	  Account compromise	    Session control

# Framework Comparison
Flask vs Django
Feature	       Flask	            Django
Type	       Micro-framework	    Full framework
Flexibility    High	                Moderate
Complexity	   Low	                High

 Justification:
Flask was chosen due to its lightweight nature and flexibility, allowing rapid development of a Minimum Viable Product.

# Software Design Principles
-	Separation of Concerns 
-	Modular structure 
-	RESTful API design 
	GET    Retrieve 
	POST   Create 
	PUT    Update 
	DELETE Remove 

# Legal & Ethical Considerations
-	GDPR compliance (user data protection) 
-	Secure password storage 
-	Ethical responsibility for shared content 
-	Prevention of harmful links 

# Technical Challenges
-	Session management debugging 
-	Frontend-backend integration 
-	Dynamic UI rendering 
-	Handling API errors 

# Reflection
Integration of Flask and MongoDB involved special consideration of database connections and flow of data. Structured routing and validation were used to solve challenges.

The project has been a success in terms of full-stack development but scalability and performance can be improved in the future.

# Testing
Tested features:
-	Authentication 
-	Resource posting 
-	Search functionality 
-	Profile updates 
-	AI tools 

# Future Enhancements
-	Recommendation system 
-	Bookmark feature 
-	Cloud deployment (Docker/AWS) 
-	Messaging system 
-	Advanced filtering 

# Replication Guide
To replicate this project:
-	Clone repository 
-	Install dependencies 
-	Configure MongoDB 
-	Run Flask server 
-	Access via browser 

# References
-	Flask Documentation 
-	MongoDB Documentation 
-	MDN Web Docs 
-	DigitalOcean Flask Guide 
-	REST API Design Guide 

# Generative AI Disclosure
This assignment used generative AI in the following ways: brainstorming, planning, feedback, and editing.
