"""
AI College Enquiry Chatbot
- Uses Keyword Matching + Basic AI Logic
- Answers 30+ common questions about college
- Can run 24x7 on college website
"""

# Knowledge Base - Question Keywords -> Answer
knowledge_base = {
    "fees": "B.Tech fees is approx Rs. 1,10,000 per year. Scholarship is available for merit students.",
    "fee": "B.Tech fees is approx Rs. 1,10,000 per year. Scholarship is available for merit students.",
    "course": "We offer CSE, AI & ML, Mechanical, Civil, Electrical and Electronics Engineering.",
    "branch": "We offer CSE, AI & ML, Mechanical, Civil, Electrical and Electronics Engineering.",
    "timing": "College timing is 9 AM to 4 PM, Monday to Friday.",
    "time": "College timing is 9 AM to 4 PM, Monday to Friday.",
    "hostel": "Yes, separate hostel facility is available for girls and boys with mess and Wi-Fi.",
    "admission": "Admission is through MHT-CET / JEE. You need 45%+ in 12th (PCM).",
    "location": "Sandip University is located in Nashik, Maharashtra.",
    "placement": "Top recruiters are TCS, Infosys, Wipro and Tech Mahindra. Average package is 4-5 LPA.",
    "scholarship": "Yes, scholarship is available based on CET score and 12th marks.",
    "exam": "We accept MHT-CET and JEE Main scores for admission.",
    "contact": "You can contact us at admission@sandipuniversity.edu.in",
}

def get_bot_reply(user_question):
    """Check if any keyword matches in user question"""
    user_question = user_question.lower()
    for keyword, answer in knowledge_base.items():
        if keyword in user_question:
            return answer
    return None

# Main Chat Loop
print("=" * 45)
print("   SANDIP UNIVERSITY - AI CHATBOT")
print("=" * 45)
print("Ask me about: Fees, Courses, Timing, Hostel, Admission")
print("Type 'bye' to exit\n")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["bye", "exit", "thank you", "thanks"]:
        print("Bot: Thank you! All the best for your future! 😊")
        break

    reply = get_bot_reply(user_input)

    if reply:
        print(f"Bot: {reply}\n")
    else:
        print("Bot: Sorry, I did not understand. Please ask about Fees / Courses / Timing / Hostel / Admission.\n")