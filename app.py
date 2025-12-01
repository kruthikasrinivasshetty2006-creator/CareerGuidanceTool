# app.py
import streamlit as st
from PIL import Image

# Optional: add a logo (save a small image in the same folder as 'career_logo.png')
# Uncomment the next two lines if you have a logo
# image = Image.open("career_logo.png")
# st.image(image, width=200)

# App Title and Description
st.title("Career Guidance Suggestion Tool 🎯")
st.subheader("Answer a few questions and get career suggestions! 💡")

# Sidebar for user inputs
st.sidebar.header("Tell us about yourself")

# Favorite subjects
subjects = st.sidebar.multiselect(
    "Select your favorite subjects:",
    ["Math", "Science", "Computer Science", "Biology", "English", "Arts"]
)

# Interests
interests = st.sidebar.multiselect(
    "Select your interests:",
    ["Coding", "Research", "Design", "Teaching", "Healthcare", "Management"]
)

# Strengths
strengths = st.sidebar.radio(
    "Select your strongest skill:",
    ["Analytical Thinking", "Creativity", "Leadership", "Problem Solving", "Communication"]
)

# Function to suggest careers
def suggest_career(subjects, interests, strengths):
    suggestions = []

    # Example rules
    if "Computer Science" in subjects or "Coding" in interests:
        suggestions.append("Software Developer / AI Engineer")
    if "Biology" in subjects or "Healthcare" in interests:
        suggestions.append("Doctor / Biotech Researcher")
    if "Math" in subjects or strengths == "Analytical Thinking":
        suggestions.append("Data Analyst / Statistician")
    if "Design" in interests or strengths == "Creativity":
        suggestions.append("Graphic Designer / UX Designer")
    if strengths == "Leadership" or "Management" in interests:
        suggestions.append("Project Manager / Entrepreneur")
    if strengths == "Communication" or "Teaching" in interests:
        suggestions.append("Teacher / Counselor")

    # If no matches, show general suggestion
    if not suggestions:
        suggestions.append("Explore multiple career options!")

    return suggestions

# Button to get career suggestions
if st.button("Get Career Suggestions"):
    careers = suggest_career(subjects, interests, strengths)
    st.success("Based on your answers, you can consider:")
    for career in careers:
        st.markdown(f"✅ **{career}**")
