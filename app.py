import streamlit as st
import langchain_helper

# Page configuration
st.set_page_config(
    layout="centered",
    page_title="2026 Restaurant Name and Menu Generator", 
    page_icon="🍽️"
)

# Header section
st.title("🍽️ 2026 Restaurant Name and Menu Generator using AI")
st.markdown(
    """
   Select a cousine from the sidebar, and our AI will dream up a 
   **unique resturant name** and a **signature menu** for you!
    """
)
# Sidebar for cuisine selection
st.sidebar.image("https://static.vecteezy.com/system/resources/previews/010/411/845/original/restaurant-logo-design-template-free-vector.jpg")
st.sidebar.title("Configuration")

# Cuisine selection dropdown
cuisine = st.sidebar.selectbox(
    "Choose a Cuisine Type:",
    ("Italian", "Chinese", "Mexican", "Indian", "French", "Japanese", "Mediterranean", "Thai", "American", "Spanish")
)

# Main Logic
if cuisine:
    with st.spinner(f"Our AI chef is creating {cuisine} ideas..."):
        try:
             # call the backend fn
            response=langchain_helper.generate_resturant_name_and_items(cuisine)
            # Display the resturant name
            st.divider()
            st.markdown(f" ### Recommended Name:")
            st.success(f"**{response['resturant_name']}**")
            # Display the menu items
            st.markdown(f" ### Suggested Menu Items:")
            # Split items and clean them up
            menu_items = response['menu_items'].split(",")
            for item in menu_items:
                st.write(f"✨{item.strip()}")
        except Exception as e:
            st.error(f"❌ An error occurred: {e}")
            st.exception(e)
