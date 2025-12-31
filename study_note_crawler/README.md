# Zero-to-Hero Study Note Crawler

This project is a CrewAI-based application that takes a URL as input, crawls the content, and generates a comprehensive "Zero-to-Hero" study guide.

## Agents

1.  **Web Content Researcher**: Uses the `ScrapeWebsiteTool` to extract text and structure from the given URL.
2.  **Technical Educator**: Processes the raw content and structures it into a beginner-to-advanced learning path.

## Setup

1.  Ensure you have Python >=3.10 and <3.13.
2.  Install dependencies (using `uv`, `poetry`, or `pip`):

    ```bash
    pip install .
    ```

    Or if you are in the root of the monorepo and using a tool like `uv`:

    ```bash
    uv pip install -e .
    ```

3.  Set your OpenAI API key (or other model provider):

    ```bash
    export OPENAI_API_KEY=sk-...
    ```

## Usage

Run the crawler by passing the URL as an argument:

```bash
study_note_crawler "https://docs.python.org/3/tutorial/"
```

Or run interactively:

```bash
study_note_crawler
# Then paste the URL when prompted
```

## Output

The script will generate a `study_notes.md` file in the current directory containing the structured study guide.
