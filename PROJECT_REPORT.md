# CAMPUS LOST & FOUND – INTELLIGENT AI AGENT
## Mini Project Report

**Course:** Artificial Intelligence  
**Project Type:** Software-based Python AI Agent  
**Student Name:** ____________________  
**USN / Roll Number:** ____________________  
**Department:** ____________________  
**Institution:** ____________________  
**Academic Year:** 2026–2027

---

## Abstract
Campus Lost & Found – Intelligent AI Agent is a Python-based application designed to assist students in identifying possible matches between lost and found belongings. Users submit a title, description, category and location. The agent compares reports using Natural Language Processing techniques, ranks possible matches and displays a confidence-style score. The application uses Streamlit for the interface and SQLite for storing reports. The project demonstrates an AI agent that observes user input, analyses available information, selects and ranks candidate reports, and presents recommendations to support a real-world campus problem.

## 1. Introduction
Students may lose personal belongings in classrooms, libraries, cafeterias and other campus areas. Manually checking notice boards or messaging groups can take time. This project provides a central digital platform where lost and found reports can be recorded and compared automatically. The system is designed as a decision-support tool; a suggested match must be verified by an authorised person.

## 2. Problem Statement
There is often no centralised and intelligent method to compare lost-item reports with found-item reports on a campus. Manual searching is time-consuming and may miss matches when users describe the same object using different words. The proposed agent ranks likely matches using text similarity and supporting information such as category and location.

## 3. Objectives
1. Develop a software-based intelligent agent using Python.
2. Allow users to submit lost and found item reports.
3. Store reports in a local SQLite database.
4. Compare descriptions using TF-IDF and cosine similarity.
5. Consider category and location when ranking matches.
6. Display ranked suggestions through a simple web interface.
7. Demonstrate the system using sample and user-entered records.

## 4. Existing System
In a manual process, a person may check notice boards, group messages or ask campus staff. This process can be slow, depends on users seeing the same message and does not automatically compare descriptions.

## 5. Proposed System
The proposed system stores reports in one database. When a user selects a report, the agent searches for reports of the opposite type (Lost versus Found). It calculates a combined score, sorts the candidates and displays the highest-ranked suggestions.

## 6. Tools and Technologies
- **Python:** application logic.
- **Streamlit:** interactive web interface.
- **Scikit-learn:** TF-IDF vectorization and cosine similarity.
- **SQLite:** local database.
- **Pandas:** tabular display of reports.

## 7. System Architecture
User → Streamlit Interface → SQLite Report Database → AI Matching Agent → TF-IDF Text Vectorization → Cosine Similarity and Weighted Scoring → Ranked Match Results → User.

## 8. AI Agent Design
### Perception
The agent receives report type, title, description, category and location.

### Processing
The agent selects open reports with the opposite report type. It converts the title and description into TF-IDF vectors and calculates cosine similarity. It also compares category and location.

### Decision-making
The final score is calculated as:

**Final Score = (0.70 × Text Similarity) + (0.20 × Category Match) + (0.10 × Location Similarity)**

The score is converted to a percentage and used to rank possible matches. The labels are:
- 55% or above: High potential match
- 30% to below 55%: Possible match
- Below 30%: Low-confidence suggestion

These are project demonstration thresholds and should be evaluated with real campus data before operational use.

### Action
The agent displays ranked candidate reports and their component scores. It does not automatically declare ownership or close a report.

## 9. Modules
1. Dashboard – shows report statistics and recent reports.
2. Report an Item – accepts lost/found report details.
3. AI Match Finder – ranks possible matches.
4. Manage Reports – allows an open report to be marked closed.
5. Database – stores and retrieves report information.

## 10. Algorithm
1. Start the application and initialise the SQLite database.
2. Receive the selected lost or found report.
3. Retrieve all reports from the database.
4. Filter out the selected report, closed reports and reports of the same type.
5. Combine title and description for each candidate.
6. Convert the text into TF-IDF vectors.
7. Calculate cosine similarity.
8. Calculate category and location scores.
9. Apply the weighted scoring formula.
10. Sort candidates in descending score order.
11. Display the ranked results.
12. Stop.

## 11. Testing
| Test case | Input / action | Expected result |
|---|---|---|
| Add lost report | Complete lost-item form | Report saved |
| Add found report | Complete found-item form | Report saved |
| Empty form | Leave required fields blank | Validation message |
| Matching | Similar lost and found descriptions | Candidate ranked |
| Same report type | Compare Lost with Lost | Not shown as a match |
| Closed report | Close a report | Excluded from future matches |
| Empty database | Open match finder without reports | Helpful message |

**Actual test results:** Fill this column after running each test on your computer and attach screenshots of the real application.

## 12. Advantages
- Reduces manual searching.
- Compares descriptions automatically.
- Ranks possible matches.
- Stores reports centrally.
- Easy-to-use interface.
- Can be extended for a larger campus.

## 13. Limitations
- Text matching may not understand every synonym or paraphrase.
- Scores depend on the quality of user descriptions.
- The prototype uses a local database.
- It does not verify ownership.
- It does not send notifications.

## 14. Future Enhancements
- Add student and staff authentication.
- Add image-based item matching.
- Add email or in-app notifications.
- Support multiple campus locations.
- Add multilingual descriptions.
- Deploy the application on a secure campus server.

## 15. Conclusion
The Campus Lost & Found Intelligent AI Agent demonstrates how Python and Natural Language Processing can be used to solve a practical campus problem. It accepts lost and found reports, analyses their descriptions, calculates similarity scores and ranks possible matches. The project combines an interactive interface, database management and an AI decision-making component. It provides a useful prototype that can be improved with image recognition, notifications and secure campus integration.

## 16. References
1. Scikit-learn documentation, “Cosine similarity.” https://scikit-learn.org/stable/modules/metrics.html
2. Scikit-learn documentation, “Feature extraction and TF-IDF.” https://scikit-learn.org/stable/modules/feature_extraction.html
3. Streamlit documentation. https://docs.streamlit.io/
4. Python documentation. https://docs.python.org/3/
5. SQLite documentation. https://www.sqlite.org/docs.html

## Appendix A – Source Code
The complete Python source code is included in the project repository: `app.py`, `agent.py` and `database.py`.

## Appendix B – Screenshots
Insert genuine screenshots captured after running the application:
1. Dashboard with sample reports.
2. Report submission form.
3. AI matching results showing ranked matches.
4. Manage Reports page.
