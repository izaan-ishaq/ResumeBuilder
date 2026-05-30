import streamlit as st
from groq import Groq
import os

API_KEY = os.environ.get("GROQ_API_KEY")

client = Groq(api_key=API_KEY)

st.set_page_config(page_title="AI Resume Builder", page_icon="📄")
st.title("📄 AI Resume Builder")
st.write("Fill in your details and AI will generate your professional resume!")

name = st.text_input("Full Name", placeholder="e.g. Muhammad Izaan Ishaq")
email = st.text_input("Email Address", placeholder="e.g. izaan@gmail.com")
phone = st.text_input("Phone Number", placeholder="e.g. 0300-1234567")
education = st.text_area("Education", placeholder="e.g. BS Software Engineering, Hamdard University, 2024")
skills = st.text_area("Skills", placeholder="e.g. Python, Machine Learning, Web Development")
experience = st.text_area("Experience (if any)", placeholder="e.g. Intern at XYZ Company, 2023")
job_role = st.text_input("Target Job Role", placeholder="e.g. AI Engineer, Data Scientist")
tone = st.selectbox("Resume Tone", ["Formal", "Creative", "Simple"])

if st.button("Generate Resume ✨"):

    if not name or not education or not skills or not job_role:
        st.warning("Please fill in Name, Education, Skills, and Job Role at minimum.")

    else:
        with st.spinner("AI is generating your resume... Please wait ⏳"):

            basic_prompt = f"Write a resume for {name} who wants to work as {job_role}."

            structured_prompt = f"""
            Create a professional resume with these sections:
            - Name: {name}
            - Email: {email}
            - Phone: {phone}
            - Objective: Write a 2-line career objective for {job_role}
            - Education: {education}
            - Skills: {skills}
            - Experience: {experience}
            - Target Role: {job_role}
            """

            role_based_prompt = f"""
            You are an expert professional resume writer with 10 years of experience
            helping candidates get hired at top companies.

            Your task is to write a complete, polished, and ATS-friendly resume
            in {tone} tone for the following candidate:

            Candidate Details:
            - Full Name: {name}
            - Email: {email}
            - Phone: {phone}
            - Education: {education}
            - Skills: {skills}
            - Work Experience: {experience}
            - Target Job Role: {job_role}

            Format the resume exactly like this:

            # {name}
            Email: {email} | Phone: {phone}

            ---

            ## Career Objective
            Write 2 to 3 lines here tailored to {job_role}

            ---

            ## Education
            Write education details here

            ---

            ## Technical Skills
            Write skills here in clean bullet points using -

            ---

            ## Work Experience
            Write experience here. If no experience write: Fresh Graduate seeking opportunities in {job_role}

            ---

            ## Personal Statement
            Write 2 lines about the candidate personality and goals

            ---

            Rules:
            - Use exactly the headings shown above
            - Use ## for all section headings
            - Use bullet points with - for skills and experience
            - Do NOT use ** anywhere
            - Keep tone as {tone}
            - Do not add fake information
            - Make it look like a real professional CV

            Generate the resume now:
            """

            try:
                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a professional resume writer. Always generate clean, well formatted resumes."
                        },
                        {
                            "role": "user",
                            "content": role_based_prompt
                        }
                    ],
                    max_tokens=1500,
                    temperature=0.7
                )

                resume_text = response.choices[0].message.content

                st.success("✅ Resume Generated Successfully!")
                st.subheader("Your AI Generated Resume:")
                st.markdown(resume_text)

                st.download_button(
                    label="⬇️ Download Resume as Text File",
                    data=resume_text,
                    file_name=f"{name}_Resume.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")
                st.info("Please check your API key and internet connection.")

st.markdown("---")
st.caption("⚠️ Disclaimer: This AI tool helps generate resume content. Please review before submitting to employers. No data is stored.")