from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import ScrapeWebsiteTool

@CrewBase
class StudyNoteCrawlerCrew:
    """StudyNoteCrawler crew"""

    @agent
    def researcher(self) -> Agent:
        return Agent(
            role="Web Content Researcher",
            goal="Extract comprehensive content from the provided URL",
            backstory="""You are an expert researcher. Your job is to visit websites,
            understand their structure, and extract all relevant information needed
            to learn a subject from scratch. You pay attention to details, code examples,
            and structural hierarchy.""",
            tools=[ScrapeWebsiteTool()],
            verbose=True,
        )

    @agent
    def technical_writer(self) -> Agent:
        return Agent(
            role="Technical Educator",
            goal="Create a structured 'Zero-to-Hero' study guide based on extracted content",
            backstory="""You are a world-class technical educator. You take raw information
            and transform it into engaging, easy-to-understand, yet comprehensive study notes.
            You structure content logically: Introduction -> Basic Concepts -> Intermediate Topics -> Advanced Mastery.
            You include code snippets where available and explain them clearly.""",
            verbose=True,
        )

    @task
    def extract_content_task(self) -> Task:
        return Task(
            description="""Visit the website: {url}
            Scrape the content. Focus on the main educational material.
            Ignore navigation bars, ads, and footers.
            Gather all text, code snippets, and section headers.""",
            expected_output="A comprehensive text document containing all the raw educational content from the URL.",
            agent=self.researcher()
        )

    @task
    def write_guide_task(self) -> Task:
        return Task(
            description="""Using the extracted content, create a 'Zero to Master' study note.
            The note must be in Markdown format.
            Structure:
            1. Title & Overview
            2. Prerequisites (if any)
            3. Chapter 1: Foundations (The 'Zero' part)
            4. Chapter 2: Core Concepts
            5. Chapter 3: Advanced Techniques (The 'Master' part)
            6. Summary & Next Steps

            Ensure the tone is encouraging and educational.
            If the scraped content is limited, structure what is available as best as possible within this framework.""",
            expected_output="A detailed Markdown file containing the 'Zero to Master' study guide.",
            agent=self.technical_writer(),
            output_file="study_notes.md"
        )

    @crew
    def crew(self) -> Crew:
        """Creates the StudyNoteCrawler crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
