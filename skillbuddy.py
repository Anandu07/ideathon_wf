import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import random

# Set page configuration
st.set_page_config(
    page_title="SkillSquad - AI-Powered Peer Learning",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 1rem;
    }
    .card {
        background-color: #f9f9f9;
        border-radius: 10px;
        padding: 15px;
        margin-bottom: 20px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    .skill-badge {
        display: inline-block;
        padding: 5px 10px;
        margin: 5px;
        border-radius: 15px;
        background-color: #e3f2fd;
        color: #0d47a1;
        font-size: 0.8rem;
    }
    .mission-card {
        background-color: #f5f5f5;
        border-left: 5px solid #4CAF50;
        padding: 15px;
        margin-bottom: 15px;
        border-radius: 5px;
    }
    .squad-member {
        display: flex;
        align-items: center;
        margin-bottom: 10px;
    }
    .squad-member img {
        border-radius: 50%;
        margin-right: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Mock data functions
def generate_mock_user():
    return {
        "name": "Alex Johnson",
        "institution": "ITI Mumbai",
        "course": "Electronics & Communication",
        "semester": 3,
        "learning_goals": ["Circuit Design", "Microcontrollers", "IoT Integration"],
        "profile_completion": 78
    }

def generate_skill_data():
    skills = ["Circuit Design", "Microcontrollers", "IoT Integration", "Digital Signal Processing", 
              "PCB Design", "Communication Systems", "Embedded Systems", "VLSI Design"]
    
    skill_levels = np.random.randint(20, 90, len(skills))
    confidence = np.random.randint(30, 95, len(skills))
    interest = np.random.randint(40, 100, len(skills))
    
    return pd.DataFrame({
        "Skill": skills,
        "Proficiency": skill_levels,
        "Confidence": confidence,
        "Interest": interest
    })

def generate_peer_squads():
    squads = []
    for i in range(3):
        squad_id = f"SQUAD-{100+i}"
        members = []
        for j in range(random.randint(3, 5)):
            members.append({
                "name": f"Peer {chr(65+j)}",
                "avatar": f"https://picsum.photos/seed/{squad_id}-{j}/50/50.jpg",
                "strengths": random.sample(["Theory", "Practical", "Communication", "Problem Solving", "Creativity"], 2),
                "availability": random.choice(["Weekdays", "Weekends", "Flexible"]),
                "location": random.choice(["Mumbai", "Pune", "Delhi", "Bangalore"]),
                "match_score": random.randint(70, 95)
            })
        squads.append({
            "id": squad_id,
            "members": members,
            "status": random.choice(["Active", "Forming", "Invited"]),
            "shared_skills": random.sample(["Circuit Design", "Microcontrollers", "IoT Integration"], 2)
        })
    return squads

def generate_missions():
    missions = [
        {
            "title": "Build a Circuit Together",
            "description": "Design and build a simple amplifier circuit with your squad. Submit a video demo explaining your design choices.",
            "deadline": (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d"),
            "points": 150,
            "difficulty": "Intermediate",
            "participants": 12
        },
        {
            "title": "Peer Review Challenge",
            "description": "Review and provide feedback on at least 2 squad members' microcontroller projects. Focus on code efficiency and hardware integration.",
            "deadline": (datetime.now() + timedelta(days=5)).strftime("%Y-%m-%d"),
            "points": 100,
            "difficulty": "Beginner",
            "participants": 8
        },
        {
            "title": "IoT Integration Sprint",
            "description": "Connect a sensor to a cloud platform and create a simple dashboard. Work with your squad to implement different components.",
            "deadline": (datetime.now() + timedelta(days=10)).strftime("%Y-%m-%d"),
            "points": 200,
            "difficulty": "Advanced",
            "participants": 6
        }
    ]
    return missions

def generate_labs():
    labs = [
        {
            "name": "Electronics Lab 1",
            "location": "Main Building, Floor 2",
            "equipment": ["Oscilloscopes", "Multimeters", "Soldering Stations", "Power Supplies"],
            "availability": {
                "Monday": ["9:00-11:00", "14:00-16:00"],
                "Tuesday": ["10:00-12:00", "15:00-17:00"],
                "Wednesday": ["9:00-11:00", "13:00-15:00"],
                "Thursday": ["10:00-12:00", "14:00-16:00"],
                "Friday": ["9:00-11:00", "15:00-17:00"]
            },
            "capacity": 8,
            "booked_slots": 3
        },
        {
            "name": "Microcontroller Lab",
            "location": "Tech Building, Floor 3",
            "equipment": ["Arduino Kits", "Raspberry Pi", "Sensors", "Actuators"],
            "availability": {
                "Monday": ["10:00-12:00", "14:00-16:00"],
                "Tuesday": ["9:00-11:00", "15:00-17:00"],
                "Wednesday": ["10:00-12:00", "13:00-15:00"],
                "Thursday": ["9:00-11:00", "14:00-16:00"],
                "Friday": ["10:00-12:00", "15:00-17:00"]
            },
            "capacity": 10,
            "booked_slots": 5
        },
        {
            "name": "IoT Innovation Lab",
            "location": "Innovation Center, Floor 1",
            "equipment": ["IoT Development Kits", "Cloud Access", "3D Printers", "Testing Equipment"],
            "availability": {
                "Monday": ["9:00-12:00", "14:00-17:00"],
                "Tuesday": ["9:00-12:00", "14:00-17:00"],
                "Wednesday": ["9:00-12:00", "14:00-17:00"],
                "Thursday": ["9:00-12:00", "14:00-17:00"],
                "Friday": ["9:00-12:00", "14:00-17:00"]
            },
            "capacity": 12,
            "booked_slots": 7
        }
    ]
    return labs

def generate_study_spaces():
    spaces = [
        {
            "name": "Group Study Room A",
            "location": "Library, Floor 2",
            "capacity": 6,
            "amenities": ["Whiteboard", "Projector", "Power Outlets"],
            "availability": "Available Now",
            "distance": "0.3 km"
        },
        {
            "name": "Collaboration Hub",
            "location": "Student Center, Floor 1",
            "capacity": 10,
            "amenities": ["Smart Board", "Video Conference", "Computers"],
            "availability": "Available in 30 min",
            "distance": "0.5 km"
        },
        {
            "name": "Tech Lounge",
            "location": "Engineering Building, Ground Floor",
            "capacity": 8,
            "amenities": ["Large Screens", "Comfortable Seating", "Snack Vending"],
            "availability": "Available in 1 hour",
            "distance": "0.2 km"
        }
    ]
    return spaces

# Initialize session state
if 'user' not in st.session_state:
    st.session_state.user = generate_mock_user()
if 'skills' not in st.session_state:
    st.session_state.skills = generate_skill_data()
if 'squads' not in st.session_state:
    st.session_state.squads = generate_peer_squads()
if 'missions' not in st.session_state:
    st.session_state.missions = generate_missions()
if 'labs' not in st.session_state:
    st.session_state.labs = generate_labs()
if 'study_spaces' not in st.session_state:
    st.session_state.study_spaces = generate_study_spaces()

# Sidebar navigation
st.sidebar.title("SkillSquad Navigation")
page = st.sidebar.radio("Go to", [
    "Dashboard", 
    "My Skills", 
    "Peer Squads", 
    "Collaborative Missions",
    "Lab & Study Spaces",
    "AI Tutor Chat"
])

# Main content based on selected page
if page == "Dashboard":
    st.markdown('<div class="main-header">SkillSquad Dashboard</div>', unsafe_allow_html=True)
    
    # User profile card
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader(f"Welcome back, {st.session_state.user['name']}!")
        st.write(f"**Institution:** {st.session_state.user['institution']}")
        st.write(f"**Course:** {st.session_state.user['course']}")
        st.write(f"**Semester:** {st.session_state.user['semester']}")
        
        st.write("**Learning Goals:**")
        for goal in st.session_state.user['learning_goals']:
            st.markdown(f'<span class="skill-badge">{goal}</span>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("Profile Completion")
        st.progress(st.session_state.user['profile_completion'] / 100)
        st.write(f"{st.session_state.user['profile_completion']}% Complete")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Recent activity
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Recent Activity")
    activity_data = pd.DataFrame({
        "Activity": ["Completed Mission", "Joined Squad", "Booked Lab", "Submitted Review"],
        "Date": ["2025-11-05", "2025-11-04", "2025-11-03", "2025-11-02"],
        "Points": [150, 50, 25, 75]
    })
    st.dataframe(activity_data, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Upcoming events
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Upcoming Events")
    events_data = pd.DataFrame({
        "Event": ["Squad Meetup", "Lab Session", "Mission Deadline", "Peer Review"],
        "Date": ["2025-11-10", "2025-11-12", "2025-11-15", "2025-11-18"],
        "Time": ["14:00", "10:00", "23:59", "16:00"]
    })
    st.dataframe(events_data, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

elif page == "My Skills":
    st.markdown('<div class="main-header">My Living Skill Graph</div>', unsafe_allow_html=True)
    
    # Skill radar chart
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Skill Proficiency & Confidence")
    
    fig = go.Figure()
    
    # Add proficiency trace
    fig.add_trace(go.Scatterpolar(
        r=st.session_state.skills['Proficiency'],
        theta=st.session_state.skills['Skill'],
        fill='toself',
        name='Proficiency',
        line_color='blue'
    ))
    
    # Add confidence trace
    fig.add_trace(go.Scatterpolar(
        r=st.session_state.skills['Confidence'],
        theta=st.session_state.skills['Skill'],
        fill='toself',
        name='Confidence',
        line_color='red'
    ))
    
    # Add interest trace
    fig.add_trace(go.Scatterpolar(
        r=st.session_state.skills['Interest'],
        theta=st.session_state.skills['Skill'],
        fill='toself',
        name='Interest',
        line_color='green'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100]
            )),
        showlegend=True,
        width=700,
        height=500
    )
    
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Skill details table
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Skill Details")
    skill_details = st.session_state.skills.copy()
    skill_details['Gap'] = skill_details['Interest'] - skill_details['Proficiency']
    skill_details = skill_details.sort_values('Gap', ascending=False)
    st.dataframe(skill_details, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # AI recommendations
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("AI Recommendations")
    st.write("Based on your skill graph, our AI recommends:")
    
    recommendations = [
        "Focus on improving **Circuit Design** - high interest but lower proficiency",
        "Find peers strong in **Digital Signal Processing** to complement your skills",
        "Consider the **IoT Integration Sprint** mission to apply your knowledge",
        "Book the **Electronics Lab** for hands-on practice this week"
    ]
    
    for rec in recommendations:
        st.write(f"• {rec}")
    st.markdown('</div>', unsafe_allow_html=True)

elif page == "Peer Squads":
    st.markdown('<div class="main-header">My Peer Squads</div>', unsafe_allow_html=True)
    
    # Display existing squads
    for squad in st.session_state.squads:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.subheader(f"{squad['id']} - {squad['status']}")
            st.write(f"Shared Skills: {', '.join(squad['shared_skills'])}")
            
            # Display squad members
            for member in squad['members']:
                st.markdown(f"""
                <div class="squad-member">
                    <img src="{member['avatar']}" width="50" height="50">
                    <div>
                        <strong>{member['name']}</strong> - Match: {member['match_score']}%<br>
                        Strengths: {', '.join(member['strengths'])} | 
                        Availability: {member['availability']} | 
                        Location: {member['location']}
                    </div>
                </div>
                """, unsafe_allow_html=True)
        
        with col2:
            if squad['status'] == "Active":
                st.button("Schedule Meetup", key=f"meetup_{squad['id']}")
                st.button("Start Chat", key=f"chat_{squad['id']}")
            elif squad['status'] == "Forming":
                st.button("Accept Invite", key=f"accept_{squad['id']}")
                st.button("Decline", key=f"decline_{squad['id']}")
            elif squad['status'] == "Invited":
                st.button("View Details", key=f"details_{squad['id']}")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Find new squad members
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Find New Squad Members")
    
    # Mock potential matches
    potential_matches = [
        {
            "name": "Sam Patel",
            "avatar": "https://picsum.photos/seed/sam/50/50.jpg",
            "strengths": ["Theory", "Problem Solving"],
            "weaknesses": ["Practical Application"],
            "location": "Mumbai",
            "match_score": 92,
            "complementary_skills": ["Circuit Design", "Digital Signal Processing"]
        },
        {
            "name": "Jordan Lee",
            "avatar": "https://picsum.photos/seed/jordan/50/50.jpg",
            "strengths": ["Practical", "Creativity"],
            "weaknesses": ["Theory"],
            "location": "Pune",
            "match_score": 87,
            "complementary_skills": ["Microcontrollers", "IoT Integration"]
        },
        {
            "name": "Taylor Kim",
            "avatar": "https://picsum.photos/seed/taylor/50/50.jpg",
            "strengths": ["Communication", "Teamwork"],
            "weaknesses": ["Technical Knowledge"],
            "location": "Mumbai",
            "match_score": 85,
            "complementary_skills": ["PCB Design", "Embedded Systems"]
        }
    ]
    
    for match in potential_matches:
        col1, col2 = st.columns([4, 1])
        with col1:
            st.markdown(f"""
            <div class="squad-member">
                <img src="{match['avatar']}" width="50" height="50">
                <div>
                    <strong>{match['name']}</strong> - Match: {match['match_score']}%<br>
                    Strengths: {', '.join(match['strengths'])} | 
                    Location: {match['location']}<br>
                    Complementary Skills: {', '.join(match['complementary_skills'])}
                </div>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.button("Connect", key=f"connect_{match['name'].replace(' ', '_')}")
    
    st.markdown('</div>', unsafe_allow_html=True)

elif page == "Collaborative Missions":
    st.markdown('<div class="main-header">Collaborative Missions</div>', unsafe_allow_html=True)
    
    # Available missions
    st.subheader("Available Missions")
    for mission in st.session_state.missions:
        st.markdown(f"""
        <div class="mission-card">
            <h3>{mission['title']}</h3>
            <p>{mission['description']}</p>
            <p><strong>Deadline:</strong> {mission['deadline']} | 
               <strong>Points:</strong> {mission['points']} | 
               <strong>Difficulty:</strong> {mission['difficulty']} | 
               <strong>Participants:</strong> {mission['participants']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns([1, 1])
        with col1:
            st.button(f"Join Mission", key=f"join_{mission['title'].replace(' ', '_')}")
        with col2:
            st.button(f"View Details", key=f"details_{mission['title'].replace(' ', '_')}")
    
    # My active missions
    st.subheader("My Active Missions")
    active_missions = st.session_state.missions[:2]  # Mock active missions
    
    for mission in active_missions:
        st.markdown(f"""
        <div class="mission-card">
            <h3>{mission['title']}</h3>
            <p>{mission['description']}</p>
            <p><strong>Deadline:</strong> {mission['deadline']} | 
               <strong>Points:</strong> {mission['points']} | 
               <strong>Difficulty:</strong> {mission['difficulty']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Progress bar
        progress = random.randint(20, 80)
        st.progress(progress / 100)
        st.write(f"Progress: {progress}%")
        
        col1, col2 = st.columns([1, 1])
        with col1:
            st.button(f"Submit Work", key=f"submit_{mission['title'].replace(' ', '_')}")
        with col2:
            st.button(f"Squad Chat", key=f"chat_{mission['title'].replace(' ', '_')}")
    
    # Completed missions
    st.subheader("Completed Missions")
    completed_missions = [
        {
            "title": "Basic Circuit Analysis",
            "completion_date": "2025-10-28",
            "points_earned": 100,
            "rating": 4.5
        },
        {
            "title": "Component Identification Challenge",
            "completion_date": "2025-10-15",
            "points_earned": 75,
            "rating": 4.0
        }
    ]
    
    for mission in completed_missions:
        col1, col2, col3 = st.columns([3, 1, 1])
        with col1:
            st.write(f"**{mission['title']}** - Completed on {mission['completion_date']}")
        with col2:
            st.write(f"Points: {mission['points_earned']}")
        with col3:
            st.write(f"Rating: {'⭐' * int(mission['rating'])}")

elif page == "Lab & Study Spaces":
    st.markdown('<div class="main-header">Lab & Study Spaces</div>', unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["Lab Booking", "Study Spaces", "Offline Meetups"])
    
    with tab1:
        st.subheader("Available Labs")
        
        for lab in st.session_state.labs:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            col1, col2 = st.columns([3, 1])
            
            with col1:
                st.subheader(lab['name'])
                st.write(f"**Location:** {lab['location']}")
                st.write(f"**Equipment:** {', '.join(lab['equipment'])}")
                st.write(f"**Capacity:** {lab['capacity']} | **Booked:** {lab['booked_slots']}")
                
                # Availability calendar (simplified)
                st.write("**Availability This Week:**")
                availability_df = pd.DataFrame(lab['availability']).T
                availability_df.columns = ['Slot 1', 'Slot 2']
                st.dataframe(availability_df, use_container_width=True)
            
            with col2:
                st.write(f"**Utilization:** {lab['booked_slots']/lab['capacity']*100:.0f}%")
                st.progress(lab['booked_slots'] / lab['capacity'])
                st.button("Book Lab", key=f"book_{lab['name'].replace(' ', '_')}")
            
            st.markdown('</div>', unsafe_allow_html=True)
    
    with tab2:
        st.subheader("Nearby Study Spaces")
        
        for space in st.session_state.study_spaces:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            col1, col2 = st.columns([3, 1])
            
            with col1:
                st.subheader(space['name'])
                st.write(f"**Location:** {space['location']}")
                st.write(f"**Capacity:** {space['capacity']} | **Distance:** {space['distance']}")
                st.write(f"**Amenities:** {', '.join(space['amenities'])}")
                st.write(f"**Status:** {space['availability']}")
            
            with col2:
                st.button("Reserve", key=f"reserve_{space['name'].replace(' ', '_')}")
                st.button("Get Directions", key=f"directions_{space['name'].replace(' ', '_')}")
            
            st.markdown('</div>', unsafe_allow_html=True)
    
    with tab3:
        st.subheader("Offline Meetup Suggestions")
        
        # AI-generated meetup suggestions
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.write("Based on your squad's availability and location, we suggest:")
        
        meetup_suggestions = [
            {
                "title": "Weekend Circuit Building Session",
                "squad": "SQUAD-100",
                "suggested_time": "Saturday, 10:00 AM - 1:00 PM",
                "location": "Electronics Lab 1",
                "reason": "All members are available and this lab has the equipment you need for your current mission."
            },
            {
                "title": "Microcontroller Project Review",
                "squad": "SQUAD-101",
                "suggested_time": "Wednesday, 2:00 PM - 4:00 PM",
                "location": "Group Study Room A",
                "reason": "Perfect for peer review before mission deadline."
            },
            {
                "title": "IoT Integration Brainstorm",
                "squad": "SQUAD-102",
                "suggested_time": "Friday, 3:00 PM - 5:00 PM",
                "location": "Tech Lounge",
                "reason": "Comfortable space for creative thinking and planning."
            }
        ]
        
        for suggestion in meetup_suggestions:
            st.markdown(f"""
            <div class="mission-card">
                <h3>{suggestion['title']}</h3>
                <p><strong>Squad:</strong> {suggestion['squad']} | 
                   <strong>Time:</strong> {suggestion['suggested_time']} | 
                   <strong>Location:</strong> {suggestion['location']}</p>
                <p><strong>Why this works:</strong> {suggestion['reason']}</p>
            </div>
            """, unsafe_allow_html=True)
            
            col1, col2 = st.columns([1, 1])
            with col1:
                st.button("Accept & Schedule", key=f"accept_{suggestion['title'].replace(' ', '_')}")
            with col2:
                st.button("Suggest Alternative", key=f"alt_{suggestion['title'].replace(' ', '_')}")
        
        st.markdown('</div>', unsafe_allow_html=True)

elif page == "AI Tutor Chat":
    st.markdown('<div class="main-header">AI Tutor Chat</div>', unsafe_allow_html=True)
    
    # Chat interface
    st.markdown('<div class="card">', unsafe_allow_html=True)
    
    # Display chat history
    chat_container = st.container()
    with chat_container:
        # Mock chat history
        chat_history = [
            {"sender": "AI Tutor", "message": "Hello! I'm your AI tutor. How can I help you with your electronics studies today?"},
            {"sender": "You", "message": "I'm having trouble understanding how to calculate the impedance in a complex circuit."},
            {"sender": "AI Tutor", "message": "I'd be happy to help with impedance calculations! Impedance in AC circuits is similar to resistance in DC circuits but includes both magnitude and phase components. For a complex circuit with resistors, capacitors, and inductors, you'll need to calculate the total impedance using complex numbers. Would you like me to walk you through a specific example?"},
            {"sender": "You", "message": "Yes, that would be helpful. Can you explain how to calculate impedance for a series RLC circuit?"},
            {"sender": "AI Tutor", "message": "Great question! For a series RLC circuit, the total impedance Z is calculated as: Z = R + j(XL - XC), where R is resistance, XL is inductive reactance (XL = 2πfL), and XC is capacitive reactance (XC = 1/(2πfC)). The j represents the imaginary unit. The magnitude of impedance is |Z| = √(R² + (XL - XC)²), and the phase angle is φ = arctan((XL - XC)/R). Would you like me to show you a numerical example with specific values?"}
        ]
        
        for chat in chat_history:
            if chat["sender"] == "AI Tutor":
                st.markdown(f"""
                <div style="display: flex; margin-bottom: 10px;">
                    <div style="background-color: #e3f2fd; padding: 10px; border-radius: 10px; max-width: 80%;">
                        <strong>{chat["sender"]}:</strong> {chat["message"]}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div style="display: flex; justify-content: flex-end; margin-bottom: 10px;">
                    <div style="background-color: #f1f8e9; padding: 10px; border-radius: 10px; max-width: 80%;">
                        <strong>{chat["sender"]}:</strong> {chat["message"]}
                    </div>
                </div>
                """, unsafe_allow_html=True)
    
    # Input area
    user_input = st.text_input("Type your message here:", key="user_input")
    
    col1, col2 = st.columns([1, 1])
    with col1:
        send_button = st.button("Send")
    with col2:
        st.button("Voice Input")
    
    # Quick suggestions
    st.subheader("Quick Suggestions")
    suggestions = [
        "Explain Ohm's Law with examples",
        "How do I read a circuit diagram?",
        "What's the difference between AC and DC?",
        "Help me with my current mission",
        "Connect me with peers who understand this topic"
    ]
    
    cols = st.columns(3)
    for i, suggestion in enumerate(suggestions):
        with cols[i % 3]:
            st.button(suggestion, key=f"suggestion_{i}")
    
    st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown("""
---
<div style="text-align: center; color: #666;">
    <p>SkillSquad - AI-Powered Peer Learning Ecosystem</p>
    <p>© 2025 SkillSquad. All rights reserved.</p>
</div>

""", unsafe_allow_html=True)
