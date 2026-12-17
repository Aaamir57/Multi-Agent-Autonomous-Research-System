import streamlit as st
from pipeline import run_research_pipeline

# Page Configuration
st.set_page_config(
    page_title="Multi-Agent Research System",
    page_icon="🤖",
    layout="wide"
)

# UI Title & Description
st.title("🤖 Multi-Agent Autonomous Research System")
st.write("Enter a research topic below to trigger the multi-agent execution pipeline.")

# Input Field
user_topic = st.text_input("Research Topic", placeholder="e.g., Quantum Computing Trends 2026")

if st.button("Start Research", type="primary"):
    if not user_topic.strip():
        st.warning("Please enter a research topic first.")
    else:
        # Progress status UI
        with st.status("🚀 Running Multi-Agent Pipeline...", expanded=True) as status:
            st.write("🔎 **Step 1:** Searching web sources...")
            
            # Execute pipeline
            results = run_research_pipeline(user_topic)
            
            st.write("📖 **Step 2:** Scraping key content...")
            st.write("✍️ **Step 3:** Drafting initial report...")
            st.write("🕵️ **Step 4:** Critic evaluating quality...")
            st.write("✨ **Step 5:** Finalizing revised report...")
            
            status.update(label="✅ Research Complete!", state="complete", expanded=False)

        # Tabs to display output cleanly
        if results and "final_report" in results:
            tab1, tab2, tab3 = st.tabs(["📄 Final Report", "💬 Critic Feedback", "🔍 Raw Research"])
            
            with tab1:
                st.subheader("Final Approved & Revised Research Report")
                st.markdown(results.get("final_report", "No report generated."))
                
                # Download button for the report
                st.download_button(
                    label="Download Report as Text",
                    data=results.get("final_report", ""),
                    file_name=f"{user_topic.replace(' ', '_')}_research.txt",
                    mime="text/plain"
                )
                
            with tab2:
                st.subheader("Critic Evaluation & Recommendations")
                st.markdown(results.get("feedback", "No feedback available."))
                
            with tab3:
                st.subheader("Extracted Search & Scraped Context")
                st.text_area("Search Results", results.get("search_results", ""), height=200)
                st.text_area("Scraped Content", results.get("scraped_content", ""), height=200)
        else:
            st.error("Failed to generate research report. Check terminal logs for errors.")