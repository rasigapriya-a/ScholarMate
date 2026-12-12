
import streamlit as st

# ==========================================
# SCHOLARMATE - FINAL HACKATHON MVP
# ==========================================

st.set_page_config(
    page_title="ScholarMate",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- CUSTOM DESIGN ----------

st.markdown("""
<style>
.stApp {
    background-color: #F7F8FC;
}
.main-title {
    font-size: 42px;
    font-weight: 800;
    color: #26345C;
}
.subtitle {
    color: #64748B;
    font-size: 17px;
}
div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E5E7EB;
}
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: white;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# ---------- OPPORTUNITY DATA ----------

opportunities = [
    {
        "title": "National Scholarship Portal",
        "category": "Scholarships",
        "provider": "Government of India",
        "description": "Explore central and state government scholarship schemes through one portal.",
        "benefit": "Varies according to the selected scheme.",
        "eligibility": "Each scholarship has its own eligibility conditions. Check the individual scheme.",
        "documents": "Documents may include income certificate, academic records, bank details and other scheme-specific proofs.",
        "deadline": "Check the individual scheme for current dates.",
        "courses": ["B.Tech", "B.E.", "B.Sc", "B.Com", "BCA", "Other"],
        "years": ["1st Year", "2nd Year", "3rd Year", "4th Year"],
        "url": "https://scholarships.gov.in/",
        "icon": "🎓"
    },
    {
        "title": "AICTE Internship Portal",
        "category": "Internships",
        "provider": "AICTE",
        "description": "Explore internship opportunities for students in different domains.",
        "benefit": "Depends on the internship and organisation.",
        "eligibility": "Check the individual internship listing for qualifications and requirements.",
        "documents": "Requirements vary by organisation. Check the internship listing.",
        "deadline": "Check individual internship listings.",
        "courses": ["B.Tech", "B.E.", "B.Sc", "B.Com", "BCA", "Other"],
        "years": ["1st Year", "2nd Year", "3rd Year", "4th Year"],
        "url": "https://internship.aicte-india.org/",
        "icon": "💼"
    },
    {
        "title": "SWAYAM Online Courses",
        "category": "Free Courses",
        "provider": "Ministry of Education, Government of India",
        "description": "Explore online courses offered by universities and institutions.",
        "benefit": "Course learning is free; certification exams may involve fees.",
        "eligibility": "Depends on the individual course.",
        "documents": "Check the selected course page for requirements.",
        "deadline": "Check course enrolment dates.",
        "courses": ["B.Tech", "B.E.", "B.Sc", "B.Com", "BCA", "Other"],
        "years": ["1st Year", "2nd Year", "3rd Year", "4th Year"],
        "url": "https://swayam.gov.in/",
        "icon": "📚"
    }
]

# ---------- SESSION STATE ----------

if "profile" not in st.session_state:
    st.session_state.profile = None

# ---------- SIDEBAR ----------

st.sidebar.title("🎓 ScholarMate")
st.sidebar.caption("Student Opportunity Assistant")
st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "My Profile", "Explore Opportunities", "About Project"]
)

st.sidebar.divider()
st.sidebar.caption("Find opportunities. Build your future.")

# ---------- HEADER ----------

st.markdown(
    '<div class="main-title">🎓 ScholarMate</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Find opportunities. Understand eligibility. Never miss a deadline.</div>',
    unsafe_allow_html=True
)

st.write("")

# ---------- DASHBOARD ----------

if page == "Dashboard":

    st.info(
        "Discover scholarships, internships and free learning resources "
        "in one place."
    )

    st.subheader("Your Opportunity Dashboard")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Scholarships", "01", "Official portal")

    with c2:
        st.metric("Internships", "01", "Official portal")

    with c3:
        st.metric("Free Courses", "01", "Official portal")

    st.divider()

    st.subheader("What can you explore?")

    a, b, c = st.columns(3)

    with a:
        st.markdown("### 🎓 Scholarships")
        st.write("Discover scholarship schemes and student support.")

    with b:
        st.markdown("### 💼 Internships")
        st.write("Explore opportunities to gain practical experience.")

    with c:
        st.markdown("### 📚 Free Courses")
        st.write("Find learning resources to develop new skills.")

    st.divider()

    st.subheader("How ScholarMate Works")

    st.write("""
    1. Create your student profile.
    2. Select your interests.
    3. Explore relevant opportunity portals.
    4. Check individual eligibility requirements.
    5. Visit the official portal for application details.
    """)

    if st.session_state.profile:
        st.success(
            "Welcome back, "
            + st.session_state.profile["name"]
            + "! Visit Explore Opportunities to continue."
        )
    else:
        st.warning("Create your profile to get started.")

# ---------- STUDENT PROFILE ----------

elif page == "My Profile":

    st.header("👤 Student Profile")

    st.write(
        "Enter your academic details to explore relevant opportunities."
    )

    existing = st.session_state.profile or {}

    with st.form("profile_form"):

        name = st.text_input(
            "Full Name",
            value=existing.get("name", "")
        )

        course_options = [
            "B.Tech", "B.E.", "B.Sc", "B.Com", "BCA", "Other"
        ]

        year_options = [
            "1st Year", "2nd Year", "3rd Year", "4th Year"
        ]

        interest_options = [
            "All", "Scholarships", "Internships", "Free Courses"
        ]

        course = st.selectbox(
            "Course",
            course_options,
            index=course_options.index(existing.get("course", "B.Tech"))
        )

        year = st.selectbox(
            "Current Year",
            year_options,
            index=year_options.index(existing.get("year", "1st Year"))
        )

        interest = st.selectbox(
            "Interested In",
            interest_options,
            index=interest_options.index(existing.get("interest", "All"))
        )

        save = st.form_submit_button(
            "Save My Profile",
            use_container_width=True
        )

        if save:
            if name.strip():
                st.session_state.profile = {
                    "name": name.strip(),
                    "course": course,
                    "year": year,
                    "interest": interest
                }
                st.success("Profile saved successfully!")
            else:
                st.error("Please enter your name.")

    if st.session_state.profile:

        st.divider()
        st.subheader("Your Saved Profile")

        p = st.session_state.profile

        x, y, z = st.columns(3)

        x.metric("Course", p["course"])
        y.metric("Year", p["year"])
        z.metric("Interest", p["interest"])

# ---------- OPPORTUNITY EXPLORER ----------

elif page == "Explore Opportunities":

    st.header("🔍 Explore Opportunities")

    profile = st.session_state.profile

    if profile:
        st.success("Recommendations prepared for " + profile["name"])
    else:
        st.info(
            "You can explore all portals now. Create a profile "
            "to see profile-based recommendations."
        )

    category = st.selectbox(
        "Select Category",
        ["All", "Scholarships", "Internships", "Free Courses"]
    )

    keyword = st.text_input(
        "Search opportunities",
        placeholder="Search by opportunity or provider..."
    )

    filtered = []

    for item in opportunities:

        category_match = (
            category == "All"
            or item["category"] == category
        )

        search_match = (
            keyword.lower() in item["title"].lower()
            or keyword.lower() in item["description"].lower()
            or keyword.lower() in item["provider"].lower()
        )

        if category_match and search_match:
            filtered.append(item)

    if profile:

        interest = profile["interest"]

        if interest != "All":
            filtered = [
                item for item in filtered
                if item["category"] == interest
            ]

        st.subheader("🎯 Recommended Opportunities")

        st.caption(
            "Recommendations are based on your selected interest. "
            "Individual eligibility must be checked on each official portal."
        )

    else:
        st.subheader("Available Opportunity Portals")

    st.write("Found", len(filtered), "opportunity portals.")

    if filtered:

        for item in filtered:

            with st.container(border=True):

                st.subheader(item["icon"] + " " + item["title"])

                st.caption(
                    item["category"] + " | " + item["provider"]
                )

                st.write(item["description"])

                left, right = st.columns(2)

                with left:
                    st.write("**Benefits**")
                    st.write(item["benefit"])

                with right:
                    st.write("**Application Dates**")
                    st.write(item["deadline"])

                with st.expander("📋 View Opportunity Details"):

                    st.write("**Eligibility Requirements**")
                    st.write(item["eligibility"])

                    st.write("**Documents to Check**")
                    st.write(item["documents"])

                    st.write("**Supported Academic Categories in This Directory**")
                    st.write(", ".join(item["courses"]))

                    st.write("**Student Years**")
                    st.write(", ".join(item["years"]))

                if profile:

                    with st.expander("💡 Why is this recommended?"):

                        st.write(
                            "Your selected interest: "
                            + profile["interest"]
                        )

                        st.write(
                            "Your academic course: "
                            + profile["course"]
                        )

                        st.write(
                            "Your current year: "
                            + profile["year"]
                        )

                        st.success(
                            "This portal is suggested based on your "
                            "selected interest. This does not confirm "
                            "that you qualify for a particular scheme "
                            "or internship."
                        )

                st.link_button(
                    "Visit Official Portal ↗",
                    item["url"],
                    use_container_width=True
                )

    else:
        st.warning(
            "No opportunities found. Try another category or keyword."
        )

# ---------- ABOUT PROJECT ----------

elif page == "About Project":

    st.header("💡 About ScholarMate")

    st.write("""
    ScholarMate is a student opportunity assistant designed to help
    students discover scholarships, internships and free courses
    through a simple and organized platform.
    """)

    st.subheader("Problem Statement")

    st.write("""
    Students often find it difficult to discover different educational
    opportunities and understand the requirements for applying.
    """)

    st.subheader("Our Solution")

    st.write("""
    ScholarMate brings useful official opportunity portals together
    and provides a simple way to explore them based on student interests.
    """)

    st.subheader("Key Features")

    st.write("""
    - Student profile management during the current session
    - Opportunity category filtering
    - Search functionality
    - Interest-based recommendations
    - Opportunity details and document information
    - Direct official portal links
    """)

    st.subheader("Technology Stack")

    st.write("""
    - Python – Programming language
    - Streamlit – Web application framework
    - VS Code – Development environment
    - Python Virtual Environment – Project package management
    """)

    st.subheader("Future Scope")

    st.write("""
    - AI-powered opportunity explanations
    - Verified scholarship database
    - Personalized eligibility analysis
    - Deadline reminders
    - Document checklist management
    """)

    st.info(
        "ScholarMate is currently a prototype. It does not verify "
        "individual eligibility, store profiles permanently or "
        "automatically track application deadlines."
    )

# ---------- FOOTER ----------

st.divider()

st.caption(
    "ScholarMate | Built for HackOdisha 6.0 | Student Opportunity Assistant"
)
