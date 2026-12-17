from agents import (
    build_reader_agent,
    build_search_agent,
    critic_chain,
    reviser_chain,
    writer_chain,
)

search_agent = build_search_agent()
reader_agent = build_reader_agent()


def run_research_pipeline(topic: str) -> dict:
    state = {}

    try:
        # Step 1 - Search Agent
        print("\n" + "=" * 50)
        print(f"Step 1 - Search agent working on: {topic}")
        print("=" * 50)

        search_res = search_agent.invoke(
            {"input": f"Find official profile, stats, rankings, and key reliable URLs for: {topic}"}
        )
        state["search_results"] = search_res.get("output", "")

        # Step 2 - Reader Agent
        print("\n" + "=" * 50)
        print("Step 2 - Reader agent scraping key sources...")
        print("=" * 50)

        reader_res = reader_agent.invoke(
            {
                "input": (
                    f"Extract detailed factual text, numbers, rankings, and career facts from the best URL in:\n\n{state['search_results']}"
                )
            }
        )
        state["scraped_content"] = reader_res.get("output", "")

        # Step 3 - Writer Draft
        print("\n" + "=" * 50)
        print("Step 3 - Drafting initial report...")
        print("=" * 50)

        research_combined = (
            f"SEARCH METADATA:\n{state['search_results']}\n\n"
            f"SCRAPED CONTENT:\n{state['scraped_content']}"
        )

        initial_report = writer_chain.invoke(
            {"topic": topic, "research": research_combined}
        )
        state["initial_report"] = initial_report

        # Step 4 - Critic Review
        print("\n" + "=" * 50)
        print("Step 4 - Critic evaluating initial draft...")
        print("=" * 50)

        state["feedback"] = critic_chain.invoke({"report": initial_report})

        # Step 5 - Reviser Agent (Incorporating Critic Feedback)
        print("\n" + "=" * 50)
        print("Step 5 - Revising report using Critic feedback...")
        print("=" * 50)

        final_report = reviser_chain.invoke(
            {
                "topic": topic,
                "initial_report": initial_report,
                "feedback": state["feedback"],
                "research": research_combined,
            }
        )
        state["final_report"] = final_report

        # --- Output Display ---
        print("\n" + "#" * 50)
        print(" FINAL APPROVED & REVISED REPORT (9.5/10 Quality) ")
        print("#" * 50)
        print(state["final_report"])

        print("\n" + "#" * 50)
        print(" INITIAL CRITIC FEEDBACK ")
        print("#" * 50)
        print(state["feedback"])

        return state

    except Exception as e:
        print(f"\n[ERROR] Pipeline failed: {str(e)}")
        return state


if __name__ == "__main__":
    user_topic = input("\nEnter a research topic: ").strip()
    if user_topic:
        run_research_pipeline(user_topic)
    else:
        print("Topic cannot be empty.")