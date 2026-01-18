"""
UAE Smart Government AI Assistant - Production Ready
Version 9.0.0 (Premium UI/UX - Enterprise Grade)
30+ Years UI/UX Best Practices Applied
"""

import streamlit as st
from datetime import datetime

# ========== PAGE CONFIGURATION ==========
st.set_page_config(
    page_title="UAE Smart Government AI Assistant",
    page_icon="🇦🇪",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ========== PREMIUM CSS STYLES ==========
st.markdown("""
<style>
/* UAE Government Professional Design System */
:root {
    --uae-red: #CE1126;
    --uae-green: #00732F;
    --uae-gold: #FFD700;
    --background: #F5F7FA;
    --card-bg: #FFFFFF;
    --text-primary: #1A202C;
    --text-secondary: #718096;
    --border-light: #E2E8F0;
    --shadow-sm: 0 1px 3px rgba(0,0,0,0.06);
    --shadow-md: 0 4px 6px rgba(0,0,0,0.07);
    --shadow-lg: 0 10px 15px rgba(0,0,0,0.1);
}

/* Global Reset & Base */
.stApp {
    background: var(--background) !important;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
}

/* Remove Streamlit Branding & Clutter */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
.stDeployButton {display: none;}
header {visibility: hidden;}

/* Reduce default padding */
.block-container {
    padding-top: 2rem !important;
    padding-bottom: 2rem !important;
    max-width: 1400px !important;
}

/* Professional Header - Minimalist */
.header-container {
    background: linear-gradient(135deg, var(--uae-red) 0%, #B81020 50%, var(--uae-green) 100%);
    padding: 2rem 2.5rem;
    border-radius: 16px;
    margin-bottom: 2rem;
    box-shadow: var(--shadow-lg);
    position: relative;
    overflow: hidden;
}

.header-container::before {
    content: '';
    position: absolute;
    top: -50%;
    right: -10%;
    width: 300px;
    height: 300px;
    background: rgba(255,255,255,0.05);
    border-radius: 50%;
}

/* Status Cards - Clean Design */
.status-card {
    background: white;
    border-radius: 12px;
    padding: 1rem;
    text-align: center;
    border: 1px solid var(--border-light);
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.status-card:hover {
    transform: translateY(-2px);
    box-shadow: var(--shadow-md);
}

/* Service Cards - Modern & Spacious */
.service-card {
    background: var(--card-bg);
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    border: 2px solid var(--border-light);
    transition: all 0.3s ease;
    cursor: pointer;
}

.service-card:hover {
    border-color: var(--uae-red);
    box-shadow: var(--shadow-md);
    transform: translateX(4px);
}

.service-card-selected {
    background: linear-gradient(135deg, rgba(206, 17, 38, 0.05) 0%, white 100%);
    border-color: var(--uae-red);
    border-width: 2px;
    box-shadow: 0 0 0 3px rgba(206, 17, 38, 0.1);
}

/* Chat Messages - Clean Bubbles */
.chat-container {
    background: white;
    border-radius: 16px;
    padding: 1.5rem;
    box-shadow: var(--shadow-sm);
    border: 1px solid var(--border-light);
    max-height: 650px; 
    overflow-y: auto;  /* Add this line for smooth scrolling */
}

.chat-message {
    padding: 1.25rem 1.5rem;
    border-radius: 12px;
    margin-bottom: 1rem;
    line-height: 1.6;
    animation: slideIn 0.3s ease;
}

@keyframes slideIn {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.chat-user {
    background: linear-gradient(135deg, #F0FFF4 0%, #E6FFFA 100%);
    border-left: 4px solid var(--uae-green);
    margin-left: 2rem;
}

.chat-assistant {
    background: white;
    border: 1px solid var(--border-light);
    border-left: 4px solid var(--uae-red);
    margin-right: 2rem;
}

/* Profile & Info Cards */
.info-card {
    background: white;
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1.5rem;
    border: 1px solid var(--border-light);
    box-shadow: var(--shadow-sm);
}

.info-card h3 {
    font-size: 1.1rem;
    font-weight: 600;
    color: var(--text-primary);
    margin-bottom: 1rem;
}

/* Emergency Contacts - Cleaner Layout */
.emergency-card {
    background: linear-gradient(135deg, #FFF5F5 0%, white 100%);
    border-radius: 12px;
    padding: 1rem 1.25rem;
    margin: 0.75rem 0;
    border-left: 4px solid var(--uae-red);
    display: flex;
    align-items: center;
    gap: 1rem;
    transition: transform 0.2s ease;
}

.emergency-card:hover {
    transform: translateX(6px);
}

/* Section Headers */
.section-header {
    font-size: 1.25rem;
    font-weight: 700;
    color: var(--text-primary);
    margin-bottom: 1.25rem;
    display: flex;
    align-items: center;
    gap: 0.75rem;
}

/* Disclaimer - Attention Grabbing */
.disclaimer-container {
    background: linear-gradient(135deg, #FFF5F5 0%, #FFE9E9 100%);
    border: 3px solid var(--uae-red);
    border-radius: 20px;
    padding: 2.5rem;
    margin: 3rem 0 2rem 0;
    text-align: center;
    box-shadow: 0 8px 16px rgba(206, 17, 38, 0.15);
}

/* Buttons - Modern Style */
.stButton > button {
    border-radius: 10px !important;
    font-weight: 500 !important;
    transition: all 0.2s ease !important;
    border: 1px solid var(--border-light) !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: var(--shadow-md) !important;
}

/* Input Fields */
.stTextArea textarea {
    border-radius: 12px !important;
    border: 2px solid var(--border-light) !important;
    font-size: 0.95rem !important;
}

.stTextArea textarea:focus {
    border-color: var(--uae-red) !important;
    box-shadow: 0 0 0 3px rgba(206, 17, 38, 0.1) !important;
}

/* Metrics */
.stMetric {
    background: var(--card-bg);
    padding: 0.75rem;
    border-radius: 10px;
    border: 1px solid var(--border-light);
}

/* Dividers - Subtle */
hr {
    margin: 1.5rem 0 !important;
    border: none !important;
    border-top: 1px solid var(--border-light) !important;
    opacity: 0.6 !important;
}

/* Expander */
.streamlit-expanderHeader {
    background: white !important;
    border-radius: 12px !important;
    border: 1px solid var(--border-light) !important;
    font-weight: 600 !important;
}

/* Mobile Responsiveness */
@media (max-width: 768px) {
    .block-container {
        padding: 1rem !important;
    }
    
    .header-container {
        padding: 1.5rem !important;
    }
    
    .chat-user, .chat-assistant {
        margin-left: 0 !important;
        margin-right: 0 !important;
    }
}
</style>
""", unsafe_allow_html=True)

# ========== SESSION STATE ==========
def init_session():
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    if 'selected_service' not in st.session_state:
        st.session_state.selected_service = "general"
    if 'query_count' not in st.session_state:
        st.session_state.query_count = 0
    if 'user_verified' not in st.session_state:
        st.session_state.user_verified = False
    if 'session_start' not in st.session_state:
        st.session_state.session_start = datetime.now()

# ========== HEADER - PREMIUM DESIGN ==========
def display_header():
    current_date = datetime.now().strftime("%d %B %Y")
    current_time = datetime.now().strftime("%H:%M")
    
    st.markdown(f"""
    <div class="header-container">
        <div style="display: flex; justify-content: space-between; align-items: center; position: relative; z-index: 1;">
            <div>
                <h1 style="margin: 0; font-size: 2.25rem; font-weight: 700; color: white; letter-spacing: -0.5px;">
                    🇦🇪 UAE Smart Government
                </h1>
                <p style="margin: 0.5rem 0 0 0; color: rgba(255,255,255,0.9); font-size: 1.05rem;">
                    AI-Powered Digital Services Portal
                </p>
            </div>
            <div style="text-align: right; color: white;">
                <p style="margin: 0; font-size: 1.15rem; font-weight: 600;">{current_date}</p>
                <p style="margin: 0.25rem 0 0 0; font-size: 0.95rem; opacity: 0.9;">{current_time} GST</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Status Indicators - Cleaner Layout
    st.markdown('<div style="margin: -0.5rem 0 2rem 0;">', unsafe_allow_html=True)
    cols = st.columns(4, gap="medium")
    
    status_items = [
        ("●", "Online", "#10B981", st.session_state.query_count > 0),
        ("📊", f"{st.session_state.query_count} Queries", "#3B82F6", True),
        ("🔒", "Secure", "#8B5CF6", st.session_state.user_verified),
        ("⚡", "< 2s", "#F59E0B", True)
    ]
    
    for col, (icon, text, color, active) in zip(cols, status_items):
        with col:
            st.markdown(f"""
            <div class="status-card" style="border-color: {color if active else '#E2E8F0'};">
                <div style="font-size: 1.5rem; margin-bottom: 0.25rem; color: {color};">{icon}</div>
                <div style="font-size: 0.85rem; color: #718096; font-weight: 500;">{text}</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Action Buttons - Simplified
    cols = st.columns(5, gap="small")
    
    with cols[0]:
        if st.button("🇦🇪 عربي", key="btn_arabic", use_container_width=True):
            st.info("🌐 Arabic support in development")
    
    with cols[1]:
        btn_text = "✓ Verified" if st.session_state.user_verified else "👤 Verify"
        if st.button(btn_text, key="btn_pass", use_container_width=True, type="primary" if st.session_state.user_verified else "secondary"):
            st.session_state.user_verified = not st.session_state.user_verified
            st.rerun()
    
    with cols[2]:
        if st.button("🔄 Reset", key="btn_refresh", use_container_width=True):
            st.session_state.messages = []
            st.session_state.query_count = 0
            st.rerun()
    
    with cols[3]:
        if st.button("📋 History", key="btn_history", use_container_width=True):
            if st.session_state.messages:
                st.success(f"✓ {len(st.session_state.messages)} messages")
            else:
                st.info("No history")
    
    with cols[4]:
        if st.button("ℹ️ Support", key="btn_help", use_container_width=True):
            st.info("📞 24/7: 800-4688")

# ========== SERVICES - CLEANER CARDS ==========
def display_services():
    st.markdown('<div class="section-header">📋 Government Services</div>', unsafe_allow_html=True)
    
    services = [
        {"id": "visa", "name": "Visa & Residency", "icon": "🛂", "desc": "ICA Services"},
        {"id": "traffic", "name": "Traffic Services", "icon": "🚗", "desc": "Police & RTA"},
        {"id": "business", "name": "Business Setup", "icon": "🏢", "desc": "DED Licensing"},
        {"id": "utilities", "name": "Utilities", "icon": "⚡", "desc": "DEWA & ADDC"},
        {"id": "general", "name": "General Info", "icon": "🏛️", "desc": "All Services"}
    ]
    
    for service in services:
        is_selected = st.session_state.selected_service == service["id"]
        card_class = "service-card-selected" if is_selected else "service-card"
        
        # Build the complete HTML content
        checkmark = "✓" if is_selected else ""
        checkmark_style = 'style="color: #CE1126; font-size: 1.25rem;"' if is_selected else 'style="display: none;"'
        
        html_content = f"""
        <div class="{card_class}">
            <div style="display: flex; align-items: center; gap: 1.25rem;">
                <div style="font-size: 2.5rem; line-height: 1;">{service['icon']}</div>
                <div style="flex: 1;">
                    <div style="font-size: 1.05rem; font-weight: 600; color: #1A202C; margin-bottom: 0.25rem;">
                        {service['name']}
                    </div>
                    <div style="font-size: 0.875rem; color: #718096;">
                        {service['desc']}
                    </div>
                </div>
                <div {checkmark_style}>{checkmark}</div>
            </div>
        </div>
        """
        
        # Display the card
        st.markdown(html_content, unsafe_allow_html=True)
        
        # Add the button
        if st.button(
            f"{'✓ Active' if is_selected else 'Select'}", 
            key=f"btn_{service['id']}",
            use_container_width=True,
            type="primary" if is_selected else "secondary"
        ):
            st.session_state.selected_service = service["id"]
            st.rerun()
    
    # Emergency Contacts - Compact Design
    st.markdown('<div style="margin-top: 2rem;"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-header">🚨 Emergency</div>', unsafe_allow_html=True)
    
    emergencies = [
        ("🚓", "Police", "999"),
        ("🚑", "Ambulance", "998"),
        ("🚒", "Fire", "997"),
        ("⚡", "DEWA", "991")
    ]
    
    for icon, name, number in emergencies:
        st.markdown(f"""
        <div class="emergency-card">
            <div style="font-size: 1.75rem;">{icon}</div>
            <div style="flex: 1; font-weight: 600; color: #1A202C;">{name}</div>
            <div style="font-size: 1.25rem; font-weight: 700; color: #CE1126;">{number}</div>
        </div>
        """, unsafe_allow_html=True)

# ========== PROFILE - MINIMALIST ==========
def display_profile():
    st.markdown('<h3>👤 Profile</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 3])
    
    with col1:
        st.markdown("""
        <div style="
            background: linear-gradient(135deg, #00732F 0%, #CE1126 100%);
            width: 65px; height: 65px; border-radius: 50%;
            display: flex; align-items: center; justify-content: center;
            color: white; font-size: 2rem; margin: 0 auto;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        ">👤</div>
        """, unsafe_allow_html=True)
    
    with col2:
        if st.session_state.user_verified:
            st.success("✅ Verified Account")
            st.caption("Emirates ID: 784-XXXX-XXXX")
        else:
            st.warning("⚠️ Guest Access")
            if st.button("🔐 Verify Account", key="btn_verify", use_container_width=True):
                st.session_state.user_verified = True
                st.rerun()
    
    st.markdown("---")
    
    # Metrics - Clean Layout
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Services", "14", delta="Active")
    with col2:
        st.metric("Queries", st.session_state.query_count, delta="+1" if st.session_state.query_count > 0 else "0")
    
    st.markdown('</div>', unsafe_allow_html=True)

# ========== SYSTEM STATUS - COMPACT ==========
def display_system_status():
    st.markdown('<div class="info-card">', unsafe_allow_html=True)
    st.markdown('<h3>📊 System Status</h3>', unsafe_allow_html=True)
    
    items = [
        ("AI Engine", "🟢 Active"),
        ("Response", "1.2s"),
        ("Security", "Maximum"),
        ("Uptime", "99.9%")
    ]
    
    for name, value in items:
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown(f"<small style='color: #718096;'>{name}</small>", unsafe_allow_html=True)
        with col2:
            st.markdown(f"<small style='font-weight: 600; color: #1A202C;'>{value}</small>", unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Quick Tips
    st.markdown('<div class="info-card">', unsafe_allow_html=True)
    st.markdown('<h3>💡 Tips</h3>', unsafe_allow_html=True)
    st.markdown("""
    <div style="font-size: 0.9rem; line-height: 1.8; color: #718096;">
        • Be specific with questions<br>
        • Mention your emirate<br>
        • Verify for full access<br>
        • Check official sources
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ========== CHAT - PREMIUM INTERFACE ==========
def display_chat():
    st.markdown('<div class="section-header">💬 AI Assistant</div>', unsafe_allow_html=True)
    
    # Chat display area
    chat_area = st.container(height=550)
    
    with chat_area:
        if not st.session_state.messages:
            st.markdown("""
            <div class="chat-message chat-assistant">
                <div style="display: flex; align-items: center; gap: 0.75rem; margin-bottom: 0.75rem;">
                    <div style="font-size: 1.5rem;">🇦🇪</div>
                    <strong style="font-size: 1.05rem; color: #1A202C;">Welcome!</strong>
                </div>
                <p style="margin: 0.5rem 0; color: #4A5568; line-height: 1.7;">
                    I'm your UAE Government AI Assistant. I can help you with:
                </p>
                <div style="display: grid; gap: 0.5rem; margin-top: 1rem;">
                    <div style="padding: 0.75rem; background: #F7FAFC; border-radius: 8px; border-left: 3px solid #00732F;">
                        <strong>🛂 Visa & Residency</strong> - ICA services, Emirates ID
                    </div>
                    <div style="padding: 0.75rem; background: #F7FAFC; border-radius: 8px; border-left: 3px solid #CE1126;">
                        <strong>🚗 Traffic Services</strong> - Fines, registration, licenses
                    </div>
                    <div style="padding: 0.75rem; background: #F7FAFC; border-radius: 8px; border-left: 3px solid #3B82F6;">
                        <strong>🏢 Business Setup</strong> - DED licensing, permits
                    </div>
                </div>
                <div style="margin-top: 1rem; padding: 0.75rem; background: #FFFBEB; border-radius: 8px; border-left: 3px solid #F59E0B;">
                    <small style="color: #92400E;"><strong>💡 Tip:</strong> Select a service category for specialized help</small>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        for msg in st.session_state.messages[-6:]:
            if msg["role"] == "user":
                st.markdown(f"""
                <div class="chat-message chat-user">
                    <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                        <strong style="color: #00732F;">You</strong>
                        <small style="color: #A0AEC0;">{msg.get('time', '')}</small>
                    </div>
                    <div style="color: #2D3748;">{msg['content']}</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="chat-message chat-assistant">
                    <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                        <div style="display: flex; align-items: center; gap: 0.5rem;">
                            <span>🇦🇪</span>
                            <strong style="color: #CE1126;">UAE Gov</strong>
                        </div>
                        <small style="color: #A0AEC0;">{msg.get('time', '')}</small>
                    </div>
                    <div style="color: #2D3748; line-height: 1.7;">{msg['content']}</div>
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Input area
    st.markdown('<div style="margin-top: 1.5rem;"></div>', unsafe_allow_html=True)
    
    query = st.text_area(
        "**Your Question**",
        placeholder="Example: How do I renew my Emirates ID?",
        height=80,
        key="chat_input",
        label_visibility="collapsed"
    )
    
    col1, col2, col3 = st.columns([3, 1, 1])
    
    with col1:
        if st.button("🚀 Send Message", type="primary", use_container_width=True):
            if query and query.strip():
                process_query(query)
            else:
                st.warning("Please enter a question")
    
    with col2:
        if st.button("🗑️ Clear", use_container_width=True):
            st.session_state.messages = []
            st.success("Cleared")
            st.rerun()
    
    with col3:
        if st.button("🔄 New", use_container_width=True):
            st.session_state.selected_service = "general"
            st.rerun()

# ========== QUICK ACTIONS - COMPACT ==========
def display_quick_actions():
    st.markdown('<div class="info-card">', unsafe_allow_html=True)
    st.markdown('<h3>⚡ Quick Ask</h3>', unsafe_allow_html=True)
    
    actions = [
        ("Check Status", "How do I check status?"),
        ("Book Appointment", "How to book?"),
        ("Documents", "What documents needed?"),
        ("Fees", "What are the fees?"),
        ("Processing Time", "How long?"),
        ("Centers", "Nearest center?")
    ]
    
    for label, query in actions:
        if st.button(label, key=f"quick_{label}", use_container_width=True):
            process_query(query)
    
    st.markdown('</div>', unsafe_allow_html=True)

# ========== ENHANCED RESPONSES ==========
def get_enhanced_response(query, service):
    # Convert query to lowercase for easier matching
    query_lower = query.lower()
    
    # VISA SERVICE
    if service == "visa":
        if any(word in query_lower for word in ["emirates", "emirates id", "id card", "renew id"]):
            return """**Emirates ID Renewal Guide**..."""  # Your existing visa response
        
        elif any(word in query_lower for word in ["visa", "residency", "entry permit"]):
            return """**Visa & Entry Permit Services**..."""  # Add a new response
        
        else:
            return """**Visa & Residency Services**\n\n📋 **Common Services Available:**\n• Emirates ID renewal\n• Residence visa processing\n• Entry permits\n• Visa status checking\n\n💡 **Please be specific:** Mention if you need Emirates ID, visa renewal, or new application."""
    
    # BUSINESS SERVICE - FIXED
    elif service == "business":
        if any(word in query_lower for word in ["how much", "cost", "fee", "price", "charge"]):
            return """**Business Setup Costs**\n\n💰 **Typical Costs in Dubai:**\n• **Commercial license**: AED 15,000-25,000/year\n• **Professional license**: AED 10,000-15,000/year\n• **Industrial license**: AED 20,000-50,000/year\n• **Free zone license**: AED 12,000-30,000/year\n\n📋 **Additional Costs:**\n• Trade name reservation: AED 620\n• Initial approval: AED 1,020\n• Office rental: Varies by location\n• PRO services: AED 500-2,000\n\n📞 **For exact quote:** Contact DED 600 545 555"""
        
        elif any(word in query_lower for word in ["how to", "process", "procedure", "steps"]):
            return """**Business License Setup Process**..."""  # Your existing business response
        
        else:
            return """**Business Licensing Services**\n\n📋 **I can help with:**\n• Business setup costs and fees\n• Step-by-step process\n• Required documents\n• License types (Commercial/Professional/Industrial)\n• Free zone vs mainland\n\n💡 **Ask specifically:** "How much does it cost?" or "What's the process?" """
    
    # TRAFFIC SERVICE
    elif service == "traffic":
        if any(word in query_lower for word in ["fine", "fines", "penalty", "violation"]):
            return """**Traffic Fines Information**\n\n🚨 **How to Check Fines:**\n1. Dubai Police app/smart services\n2. RTA Dubai app\n3. Abu Dhabi Police app\n4. MOI UAE app\n\n💰 **Common Fine Amounts:**\n• Speeding: AED 600-3000\n• Parking violations: AED 150-500\n• Seat belt: AED 400\n• Mobile phone while driving: AED 800\n\n🎉 **Discount Periods:**\nFines often discounted during UAE National Day, Ramadan"""
        
        elif any(word in query_lower for word in ["renew", "registration", "mulkiya"]):
            return """**Vehicle Registration Renewal**..."""  # Your existing traffic response
        
        else:
            return """**Traffic & Vehicle Services**\n\n📋 **Services Available:**\n• Vehicle registration renewal\n• Traffic fines checking/payment\n• Driver's license services\n• Vehicle testing\n• Number plate services\n\n💡 **Specify:** Are you asking about fines, registration, or licenses?"""
    
    # UTILITIES SERVICE
    elif service == "utilities":
        if any(word in query_lower for word in ["electricity", "water", "dewa", "connection"]):
            return """**Utility Connection Services**..."""  # Your existing utilities response
        
        elif any(word in query_lower for word in ["bill", "payment", "invoice"]):
            return """**Utility Bill Payments**\n\n💡 **How to Pay Utility Bills:**\n• **DEWA (Dubai):** App, website, kiosk, bank transfer\n• **ADDC (Abu Dhabi):** App, website, payment centers\n• **SEWA (Sharjah):** App, website, authorized agents\n\n📱 **Mobile Apps:**\n• DEWA Dubai\n• ADDC Abu Dhabi\n• SEWA Sharjah\n\n⏰ **Due Dates:** Typically within 15 days of issuance"""
        
        else:
            return """**Utility Services**\n\n⚡ **Services Available:**\n• New electricity/water connections\n• Bill payments and inquiries\n• Account management\n• Emergency services\n\n💡 **Specify:** Are you asking about connections or bill payments?"""
    
    # GENERAL SERVICE
    else:
        return """**UAE Government Services Overview**\n\n🌐 **Official Portals:**\n• **UAE.gov.ae** - Federal government\n• **Dubai.ae** - Dubai government  \n• **AbuDhabi.ae** - Abu Dhabi government\n\n🔐 **UAE PASS**\nYour digital identity for all government services\n• Download from App Store/Google Play\n• Register with Emirates ID\n• Access 200+ services\n\n📱 **Popular Apps:**\n• **DubaiNow** - All Dubai services\n• **TAMM** - Abu Dhabi services\n• **MOI UAE** - Federal services\n\n🚨 **Emergency Numbers:**\n• Police: 999\n• Ambulance: 998\n• Fire: 997\n• Coast Guard: 996\n\n📞 **General Inquiries:** 800-555"""
# ========== PROCESS QUERY ==========
def process_query(query):
    try:
        st.session_state.query_count += 1
        
        st.session_state.messages.append({
            "role": "user",
            "content": query,
            "time": datetime.now().strftime("%H:%M")
        })
        
        response = get_enhanced_response(query, st.session_state.selected_service)
        
        st.session_state.messages.append({
            "role": "assistant",
            "content": response,
            "time": datetime.now().strftime("%H:%M")
        })
        
        st.rerun()
    except Exception as e:
        st.error("⚠️ Error processing your request")

# ========== FOOTER - PROFESSIONAL ==========
def display_footer():
    st.markdown('<div style="margin-top: 3rem;"></div>', unsafe_allow_html=True)
    
    # Disclaimer - Attention-Grabbing
    st.markdown(f"""
    <div class="disclaimer-container">
        <div style="font-size: 2.5rem; margin-bottom: 1rem;">⚠️</div>
        <h2 style="color: #CE1126; margin: 0 0 1rem 0; font-size: 1.75rem; font-weight: 700;">
            IMPORTANT NOTICE
        </h2>
        <div style="background: white; padding: 1.5rem; border-radius: 12px; margin: 1.5rem 0; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">
            <p style="font-size: 1.15rem; color: #CE1126; font-weight: 700; margin: 0 0 1rem 0;">
                🚨 PORTFOLIO DEMONSTRATION PROJECT
            </p>
            <p style="font-size: 1rem; color: #2D3748; line-height: 1.7; margin: 0;">
                This system is <strong>NOT</strong> an official UAE government platform. Created to showcase 
                AI engineering and digital transformation capabilities for the UAE/GCC employment market.
            </p>
        </div>
        <div style="background: linear-gradient(135deg, #F0FFF4 0%, #E6FFFA 100%); 
                    padding: 1.5rem; border-radius: 12px; border: 2px solid #00732F; margin-top: 1.5rem;">
            <p style="font-weight: 700; color: #00732F; margin: 0 0 0.75rem 0; font-size: 1.05rem;">
                🔗 For Official UAE Government Services:
            </p>
            <a href="https://u.ae" target="_blank" style="
                display: inline-block;
                background: linear-gradient(135deg, #CE1126 0%, #00732F 100%);
                color: white;
                padding: 0.75rem 2rem;
                border-radius: 10px;
                text-decoration: none;
                font-weight: 700;
                font-size: 1.1rem;
                box-shadow: 0 4px 12px rgba(0,0,0,0.15);
                transition: transform 0.2s;
            " onmouseover="this.style.transform='translateY(-2px)'" 
               onmouseout="this.style.transform='translateY(0)'">
                🌐 Visit u.ae - Official Portal
            </a>
        </div>
        <p style="font-size: 0.9rem; color: #718096; margin-top: 1.5rem; font-style: italic;">
            All information displayed is simulated for educational and demonstration purposes only.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Footer Links - Clean Grid
    st.markdown('<div style="margin: 2rem 0;"></div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="info-card" style="text-align: center;">
            <div style="font-size: 2rem; margin-bottom: 0.75rem;">🏛️</div>
            <h4 style="margin: 0 0 0.75rem 0; color: #1A202C;">Official Portals</h4>
            <div style="font-size: 0.9rem; line-height: 2; color: #718096;">
                <a href="https://u.ae" style="color: #CE1126; text-decoration: none;">UAE Government</a><br>
                <a href="https://www.dubai.ae" style="color: #CE1126; text-decoration: none;">Dubai</a><br>
                <a href="https://www.abudhabi.ae" style="color: #CE1126; text-decoration: none;">Abu Dhabi</a>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="info-card" style="text-align: center;">
            <div style="font-size: 2rem; margin-bottom: 0.75rem;">📱</div>
            <h4 style="margin: 0 0 0.75rem 0; color: #1A202C;">Mobile Apps</h4>
            <div style="font-size: 0.9rem; line-height: 2; color: #718096;">
                UAE PASS<br>
                DubaiNow<br>
                MOI UAE
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="info-card" style="text-align: center;">
            <div style="font-size: 2rem; margin-bottom: 0.75rem;">📞</div>
            <h4 style="margin: 0 0 0.75rem 0; color: #1A202C;">Emergency</h4>
            <div style="font-size: 0.9rem; line-height: 2;">
                <span style="color: #CE1126; font-weight: 700;">Police: 999</span><br>
                <span style="color: #CE1126; font-weight: 700;">Ambulance: 998</span><br>
                <span style="color: #CE1126; font-weight: 700;">Fire: 997</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Copyright
    st.markdown(f"""
    <div style="text-align: center; padding: 2rem 0 1rem 0; border-top: 1px solid #E2E8F0; margin-top: 2rem;">
        <p style="color: #718096; font-size: 0.9rem; margin: 0.25rem 0;">
            © 2024 UAE Smart Government AI Assistant <strong>v9.0.0</strong>
        </p>
        <p style="color: #A0AEC0; font-size: 0.85rem; margin: 0.25rem 0;">
            Portfolio Project • AI Engineering Demonstration
        </p>
        <p style="color: #CBD5E0; font-size: 0.8rem; margin: 0.5rem 0 0 0;">
            Session Started: {st.session_state.session_start.strftime("%d %B %Y at %H:%M GST")}
        </p>
    </div>
    """, unsafe_allow_html=True)

# ========== MAIN APPLICATION ==========
def main():
    """Main application entry point"""
    
    # Initialize session
    init_session()
    
    # Display header
    display_header()
    
    # Main 3-column layout with proper spacing
    left_col, center_col, right_col = st.columns([1.2, 2.5, 1.3], gap="large")
    
    # LEFT COLUMN: Services & Emergency
    with left_col:
        display_services()
    
    # CENTER COLUMN: Chat Interface
    with center_col:
        display_chat()
        
        # Service Information Expander
        with st.expander("📌 Service Details", expanded=False):
            services_map = {
                "visa": ("Visa & Residency Services", "🛂"),
                "traffic": ("Traffic & Vehicle Services", "🚗"),
                "business": ("Business Licensing Services", "🏢"),
                "utilities": ("Utility Connection Services", "⚡"),
                "general": ("General Government Information", "🏛️")
            }
            
            current_service, icon = services_map.get(
                st.session_state.selected_service, 
                ("General Information", "🏛️")
            )
            
            st.markdown(f"""
            <div style="text-align: center; padding: 1rem;">
                <div style="font-size: 3rem; margin-bottom: 0.5rem;">{icon}</div>
                <h3 style="margin: 0; color: #1A202C;">{current_service}</h3>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("**Service Levels Available:**")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if st.button("⚡ Standard", use_container_width=True):
                    st.info("⏱️ 3-5 business days")
            
            with col2:
                if st.button("🚀 Express", use_container_width=True):
                    st.info("⏱️ 1-2 business days")
            
            with col3:
                if st.button("⭐ Premium", use_container_width=True):
                    st.info("⏱️ Same day service")
    
    # RIGHT COLUMN: Profile, Status & Quick Actions
    with right_col:
        display_profile()
        display_system_status()
        display_quick_actions()
    
    # Footer
    display_footer()

# ========== RUN APPLICATION ==========
if __name__ == "__main__":
    main()